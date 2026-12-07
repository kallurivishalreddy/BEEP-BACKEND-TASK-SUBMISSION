"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from decimal import Decimal

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    years = _minimum_years(experience)
    return float(years) if isinstance(years, Decimal) else years

def _minimum_years(experience):
    if experience is None:
        return None
    e = experience.casefold()
    if re.search(r"\b(?:freshers?|intern(?:s|ships?)?)\b", e):
        return 0
    nums = re.findall(r"\d+(?:\.\d+)?|\.\d+", e)
    return min((Decimal(n) if "." in n else int(n) for n in nums), default=None)

def is_fresher(job):
    """A post is for freshers if it accepts at most one year of experience."""
    # Compare exactly without changing the public min_years return types.
    y = _minimum_years(job.get("experience"))
    return y is not None and y <= 1

def dedupe(jobs):
    """Keep the first post for each normalized company + title + city."""
    seen, out = set(), []
    for j in jobs:
        k = (j["company"].strip().casefold(), j["title"].strip().casefold(),
             normalize_city(j["city"]).casefold())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]


def fresher_feed(jobs):
    return _clean_feed(j for j in jobs if is_fresher(j))


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Find jobs by canonical city and title substring, newest first."""
    city = normalize_city(city).casefold() if city is not None else ""
    role = role_contains.strip().casefold() if role_contains is not None else ""
    matches = (j for j in jobs
               if (not city or normalize_city(j["city"]).casefold() == city)
               and (not role or role in j["title"].casefold()))
    results = fresher_feed(matches) if fresher_only else _clean_feed(matches)
    # ponytail: ISO dates sort as text; parse dates if the source adds other formats.
    return sorted(results, key=lambda j: j.get("posted_on") or "", reverse=True)
