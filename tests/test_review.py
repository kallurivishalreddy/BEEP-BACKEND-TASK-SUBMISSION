"""Held-out acceptance cases, with fixture expectations independent of the existing oracle."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from datetime import date
from http.client import HTTPConnection
import json
from pathlib import Path
from subprocess import PIPE, Popen
import sys
from urllib.parse import urlencode, urlsplit

import pytest

from jobfeed import feed


ROOT = Path(__file__).resolve().parents[1]
ALIASES = dict(zip(('bangalore', 'gurgaon', 'delhi', 'navi mumbai'),
                   ('Bengaluru', 'Gurugram', 'New Delhi', 'Mumbai')))


@pytest.fixture(scope='module')
def source():
    return json.loads((ROOT / 'data/jobs.json').read_bytes())


def canonical(raw):
    return ALIASES.get(raw.lower(), ' '.join(word.capitalize() for word in raw.split()))


def fixture_minimum(label):
    if label in ('Fresher', 'Freshers welcome', 'Internship'):
        return 0
    # Fixture ranges are ascending, and the first token is their lower bound.
    return int(label.split()[0].split('-')[0].removesuffix('+'))


def expected(source, freshers=True, city=None, fragment='', newest=True):
    winners = {}
    for row in source:
        place, role = canonical(row['city']), row['title'].lower()
        if (not freshers or fixture_minimum(row['experience']) <= 1) and (
            city is None or place == city
        ) and fragment in role:
            winners.setdefault((place, row['company'].lower(), role), dict(row, city=place))
    rows = list(winners.values())
    if not newest:
        return rows
    days = sorted({date.fromisoformat(row['posted_on']) for row in rows}, reverse=True)
    return [row for day in days for row in rows if row['posted_on'] == day.isoformat()]


def test_all_source_rows_and_search_matrix(source):
    assert len(source) == len({row['id'] for row in source}) == 325
    assert feed.load(ROOT / 'data/jobs.json') == source
    before = deepcopy(source)
    for row in source:
        assert feed.min_years(row['experience']) == fixture_minimum(row['experience']), row['id']
        assert feed.is_fresher(row) is (fixture_minimum(row['experience']) <= 1), row['id']
        assert feed.normalize_city(row['city']) == canonical(row['city']), row['id']
    assert feed.fresher_feed(iter(source)) == expected(source, newest=False)
    queries = {row['title'].split()[-1].lower() for row in source} | {'', 'not a job'}
    locations = {(row['city'], canonical(row['city'])) for row in source} | {('', None)}
    true_positive = expected_total = returned_total = cases = 0
    for freshers in (True, False):
        for raw, place in sorted(locations):
            for fragment in sorted(queries):
                want = expected(source, freshers, place, fragment)
                got = feed.search(iter(source), f' {raw.swapcase()} ', f' {fragment.upper()} ', freshers)
                assert got == want, (raw, fragment, freshers)
                true_positive += sum((Counter(r['id'] for r in got) & Counter(r['id'] for r in want)).values())
                expected_total += len(want)
                returned_total += len(got)
                cases += 1
    assert source == before
    print(f'{cases} fixture Python searches: precision {true_positive}/{returned_total}; '
          f'recall {true_positive}/{expected_total}')
    offline = {row['id'] for row in expected(source, freshers=False)}
    eligible = {row['id'] for row in source if fixture_minimum(row['experience']) <= 1}
    kept = {row['id'] for row in expected(source)}
    print(f'325 rows: {len(offline)} all-level winners; {len(eligible)} raw eligible, '
          f'{len(kept)} eligible winners, {len(eligible - kept)} eligible duplicates, '
          f'{len(source) - len(eligible)} ineligible')


@pytest.mark.parametrize('label, eligible', [
    ('1.00000000000000000001–2 years', False), ('3 to 1.00000000000000000001 years', False),
    ('0.99999999999999999999–2 years', True), ('1.00000000000000000000 years', True),
    ('1.25 years', False), ('.75 years', True), ('INTERNS', True),
    ('2 years of internal support', False), ('FRESHER-FRIENDLY', True),
])
def test_experience_eligibility_boundaries(label, eligible):
    assert feed.is_fresher({'experience': label}) is eligible


def test_min_years_keeps_its_public_return_types():
    assert feed.min_years(None) is None
    assert type(feed.min_years('3–6 years')) is int
    for label, minimum in (('2.75–3.5 years', 2.75), ('1.2 to .1 years', 0.1)):
        result = feed.min_years(label)
        assert type(result) is float and result == minimum


@pytest.mark.parametrize('experience', [{}, {'experience': None}, {'experience': ''}])
def test_unspecified_experience_does_not_hide_eligible_duplicate(experience):
    first = dict(company=' Straße ', title='Reliability Engineer', city='gUrGaOn',
                 posted_on='2026-12-01', url='https://example.invalid/first', **experience)
    second = dict(company='STRASSE', title='reliability engineer', city=' Gurugram ',
                  posted_on='2026-11-01', url='https://example.invalid/second', experience='.5–3 years')
    assert feed.is_fresher(first) is False
    assert feed.search([first, second], 'GURUGRAM', 'ENGINEER') == [dict(second, city='Gurugram')]
    assert feed.search([first, second], fresher_only=False) == [dict(first, city='Gurugram')]
    assert feed.dedupe([first, second])[0] is first


def test_stable_sort_and_copy_with_missing_dates_and_literal_role():
    common = dict(company='Test', city='Navi Mumbai', experience='Internship')
    rows = [dict(common, title=title, **fields) for title, fields in (
        ('C++ North', {}), ('C++ East', {'posted_on': '2026-11-05'}),
        ('C++ West', {'posted_on': '2026-11-05'}), ('C++ South', {'posted_on': None}),
        ('C++ Central', {'posted_on': '2026-11-06'}), ('C North', {'posted_on': '2026-12-01'}),
    )]
    before = deepcopy(rows)
    result = feed.search(iter(rows), ' mUMBAI ', ' C++ ')
    assert result == [dict(rows[i], city='Mumbai') for i in (4, 1, 2, 0, 3)]
    result[0]['city'] = 'Pune'
    assert rows == before


@pytest.fixture(scope='module')
def server():
    # Use the base interpreter on Windows as in verify.ps1, so the child PID is the server.
    with ThreadPoolExecutor(max_workers=1) as startup, Popen(
        [sys._base_executable, '-E', '-B', '-m', 'jobfeed.server', '--port', '0'],
        cwd=ROOT, stdout=PIPE, text=True,
    ) as process:
        try:
            address = startup.submit(process.stdout.readline).result(timeout=5).strip()
            assert address.startswith('Listening on http://127.0.0.1:'), address
            endpoint = urlsplit(address.removeprefix('Listening on '))
            yield endpoint.hostname, endpoint.port
        finally:
            if process.poll() is None:
                process.terminate()
            process.wait(timeout=5)
        with pytest.raises(OSError):
            request((endpoint.hostname, endpoint.port), '/jobs')


def request(server, path, method='GET'):
    connection = HTTPConnection(*server, timeout=3)
    try:
        connection.request(method, path)
        reply = connection.getresponse()
        body = reply.read()
        assert int(reply.getheader('Content-Length')) == len(body), path
        return reply.status, reply.getheader('Content-Type'), body
    finally:
        connection.close()


def test_independent_live_bodies(source, server):
    paths = [('/jobs', None, ''), ('/jobs?q=%2B', None, '+'),
             ('/jobs?q=%25', None, '%'), ('/jobs?q=%E2%9C%93', None, '✓'),
             ('/jobs?unknown=yes&fresher_only=false', None, ''),
             ('/jobs?' + urlencode({'q': '', **dict.fromkeys(map(str, range(31)), 'x')}), None, '')]
    for raw in sorted({row['city'] for row in source}):
        for fragment in ('developer', 'intern', 'associate'):
            paths.append(('/jobs?' + urlencode({'city': raw.swapcase(), 'q': fragment.upper()}),
                          canonical(raw), fragment))
    expected_total = returned_total = true_positive = empties = 0
    for path, place, fragment in paths + [paths[0]]:
        status, media_type, body = request(server, path)
        want = expected(source, city=place, fragment=fragment)
        got = json.loads(body)
        assert (status, media_type, got) == (200, 'application/json; charset=utf-8', want), path
        expected_total += len(want)
        returned_total += len(got)
        true_positive += sum((Counter(r['id'] for r in got) & Counter(r['id'] for r in want)).values())
        empties += not want
    print(f'{len(paths) + 1} held-out live successes ({empties} exact empty arrays): '
          f'precision {true_positive}/{returned_total}; recall {true_positive}/{expected_total}')


@pytest.mark.parametrize('method, path, status', [
    ('GET', '/jobs?q=%', 400), ('GET', '/jobs?q=%XZ', 400), ('GET', '/jobs?city=Pune%2', 400),
    ('GET', '/jobs?%71=a&q=', 400), ('GET', '/jobs?city=&c%69ty=Pune', 400),
    ('GET', '/jobs?q=%E2%82', 400), ('GET', '/jobs?%FF=x', 400),
    ('GET', '/jobs?' + urlencode(dict.fromkeys(map(str, range(33)), 'x')), 400),
    ('GET', '/jobs/', 404), ('POST', '/jobs?city=Pune', 501),
])
def test_live_error_contract(server, method, path, status):
    actual, media_type, body = request(server, path, method)
    assert actual == status, (method, path, status, actual)
    assert media_type.startswith('text/html') and str(status).encode() in body