"""Requirement-level regressions and an independent oracle for the starter data."""
import json
from datetime import date
from itertools import groupby
from pathlib import Path

import pytest

from jobfeed import feed


@pytest.mark.parametrize(('raw', 'expected'), [
    ('  gUrGaOn ', 'Gurugram'), ('NAVI MUMBAI', 'Mumbai'),
    ('DeLhI', 'New Delhi'), (' HYDERABAD ', 'Hyderabad'),
])
def test_city_normalization(raw, expected):
    assert feed.normalize_city(raw) == expected


@pytest.mark.parametrize(('label', 'minimum', 'eligible'), [
    ('3 to 1 YEARS', 1, True), ('0 to 1 year', 0, True),
    ('1.5-2.5 years', 1.5, False), ('2+ years', 2, False),
    ('Internship', 0, True), ('FRESHERS WELCOME', 0, True),
    ('2 years of international experience', 2, False),
    ('Not specified', None, False),
])
def test_experience(label, minimum, eligible):
    assert feed.min_years(label) == minimum
    assert feed.is_fresher({'experience': label}) is eligible


def posting(id_, title, city, experience, day, **extra):
    return dict(id=id_, company='Acme', title=title, city=city, experience=experience,
                posted_on=f'2026-11-{day:02}', **extra)


def test_dedupe_preserves_first_record_and_ignores_url():
    first = posting('a', 'Data Analyst', 'New Delhi', 'Fresher', 1, url='https://x/1')
    duplicate = dict(first, id='b', company=' ACME ', title='data ANALYST',
                     city=' DELHI ', url='https://x/2?utm_source=feed')
    other_company = dict(first, id='c', company='Other')
    other_city = dict(first, id='d', city='Pune')
    assert feed.dedupe([first, duplicate, other_company, other_city]) == [
        first, other_company, other_city,
    ]


def test_fresher_feed_keeps_first_eligible_record_and_input_order():
    senior = posting('a', 'Data Analyst', 'Delhi', '2+ years', 5)
    eligible = posting('b', 'Data Analyst', 'Delhi', 'Fresher', 2)
    other = posting('c', 'UX Designer', 'Remote', 'Internship', 4)
    duplicate = dict(eligible, id='d', city='New Delhi', posted_on='2026-11-06')
    rows = [senior, eligible, other, duplicate]
    before = [row.copy() for row in rows]
    result = feed.fresher_feed(iter(rows))
    assert result == [dict(eligible, city='New Delhi'), other]
    assert result[1] is not other
    assert rows == before


def test_search_filters_then_dedupes_and_sorts_stably():
    senior = posting('a', 'Data Analyst', 'Bangalore', '3-5 years', 9)
    first = posting('b', 'DATA ANALYST', 'bengaluru', '1-3 years', 1)
    duplicate = dict(first, id='c', city='bangalore', posted_on='2026-11-08')
    newer = posting('d', 'Business Analyst', 'BANGALORE', '0-2 yrs', 4)
    tie = posting('e', 'Analyst Intern', 'Bengaluru', 'Internship', 4)
    other_role = posting('f', 'Designer', 'Bengaluru', 'Fresher', 6)
    other_city = posting('g', 'Data Analyst', 'Pune', 'Fresher', 7)
    rows = [senior, first, duplicate, newer, tie, other_role, other_city]
    assert feed.search(iter(rows), ' bAngALore ', ' AnALyST ') == [
        dict(newer, city='Bengaluru'), tie, dict(first, city='Bengaluru'),
    ]
    assert feed.search(rows, 'Bengaluru', 'analyst', False) == [
        dict(senior, city='Bengaluru'), dict(newer, city='Bengaluru'), tie,
    ]
    assert feed.search(rows, 'Pune', 'designer') == []
    assert feed.search([]) == []


def test_search_puts_undated_jobs_last():
    undated = {'company': 'Acme', 'title': 'Designer', 'city': 'Pune', 'experience': 'Fresher'}
    dated = posting('a', 'Data Analyst', 'Pune', 'Fresher', 1)
    assert feed.search([undated, dated]) == [dated, undated]


def test_load_reads_utf8_json(tmp_path):
    path = tmp_path / 'jobs.json'
    rows = [posting('a', 'D\u00e9veloppeur', 'Pune', 'Fresher', 1)]
    path.write_text(json.dumps(rows, ensure_ascii=False), encoding='utf-8')
    assert feed.load(path) == rows


# Classify the fixture's complete vocabulary without calling the production parser or aliases.
DATA = Path(__file__).resolve().parents[1] / 'data' / 'jobs.json'
CITY_LABELS = {
    'bangalore': 'Bengaluru', 'Bengaluru': 'Bengaluru', 'Delhi': 'New Delhi',
    'New Delhi': 'New Delhi', 'Gurgaon': 'Gurugram', 'Gurugram': 'Gurugram',
    'Navi Mumbai': 'Mumbai', 'Mumbai': 'Mumbai', 'PUNE': 'Pune', 'Pune': 'Pune',
    'Hyderabad': 'Hyderabad', 'Remote': 'Remote',
}
ELIGIBLE = {
    '0-1 years': True, '0-2 yrs': True, '0 to 1 year': True, '1-3 years': True,
    'Fresher': True, 'Freshers welcome': True, 'Internship': True,
    '2+ years': False, '3-5 years': False, '5+ years': False,
}


def fixture_rows():
    rows = json.loads(DATA.read_text(encoding='utf-8'))
    assert len(rows) == len({row['id'] for row in rows}) == 325
    return rows


def expected_rows(rows, *, city=None, title_fragment='', freshers=True, newest=True):
    """Group eligible records by identity, picking the earliest source index."""
    candidates = [
        (index, dict(row, city=CITY_LABELS[row['city']])) for index, row in enumerate(rows)
        if (not freshers or ELIGIBLE[row['experience']])
        and (city is None or CITY_LABELS[row['city']] == city)
        and title_fragment in row['title'].lower()
    ]

    def identity(entry):
        row = entry[1]
        return row['city'], row['title'].lower(), row['company'].lower()

    groups = groupby(sorted(candidates, key=identity), key=identity)
    representatives = [min(group, key=lambda entry: entry[0]) for _, group in groups]
    if newest:
        representatives.sort(key=lambda entry: (-date.fromisoformat(entry[1]['posted_on']).toordinal(), entry[0]))
    else:
        representatives.sort()
    return [row for _, row in representatives]


def test_dataset_fresher_feed_matches_complete_expected_records():
    rows = fixture_rows()
    assert feed.load(DATA) == rows
    assert feed.fresher_feed(rows) == expected_rows(rows, newest=False)


@pytest.mark.parametrize(('city', 'role', 'freshers', 'canonical_city', 'fragment'), [
    (None, None, True, None, ''), (None, None, False, None, ''),
    ('pUne', ' AnALySt ', True, 'Pune', 'analyst'),
    ('NAVI MUMBAI', 'engineer', False, 'Mumbai', 'engineer'),
    ('Bangalore', None, True, 'Bengaluru', ''),
    ('  ', ' ', True, None, ''), ('Atlantis', None, True, 'Atlantis', ''),
    (None, 'intern', True, None, 'intern'),
])
def test_dataset_search_matches_complete_expected_records(city, role, freshers, canonical_city, fragment):
    rows = fixture_rows()
    assert feed.search(rows, city, role, freshers) == expected_rows(
        rows, city=canonical_city, title_fragment=fragment, freshers=freshers,
    )