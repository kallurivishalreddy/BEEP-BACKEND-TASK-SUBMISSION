"""Live HTTP checks, invoked by verify.ps1 against the launched backend."""
import json
import sys
from pathlib import Path
from statistics import median
from time import perf_counter
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import ProxyHandler, Request, build_opener

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from test_search import expected_rows, fixture_rows


def main(base_url):
    rows = fixture_rows()
    client = build_opener(ProxyHandler({}))

    def check(path, expected):
        start = perf_counter()
        with client.open(base_url + path, timeout=3) as response:
            body = response.read()
            elapsed_ms = (perf_counter() - start) * 1000
            assert response.status == 200, path
            assert response.headers.get_content_type() == 'application/json', path
            assert response.headers.get_content_charset() == 'utf-8', path
            assert int(response.headers['Content-Length']) == len(body), path
        actual = json.loads(body)
        assert actual == expected, f'{path}: expected {expected!r}, got {actual!r}'
        return len(actual), elapsed_ms

    routes = [('/jobs', None, '')]
    for raw, canonical in (
        ('pUnE', 'Pune'), ('BANGALORE', 'Bengaluru'), ('Bengaluru', 'Bengaluru'),
        (' Delhi ', 'New Delhi'), ('New Delhi', 'New Delhi'), ('GURGAON', 'Gurugram'),
        ('Gurugram', 'Gurugram'), ('Navi Mumbai', 'Mumbai'), ('Mumbai', 'Mumbai'),
        ('Hyderabad', 'Hyderabad'), ('Remote', 'Remote'), ('Atlantis', 'Atlantis'),
    ):
        routes.append(('/jobs?' + urlencode({'city': raw}), canonical, ''))
        routes.append(('/jobs?' + urlencode({'city': raw, 'q': ' AnALyST '}), canonical, 'analyst'))
    routes += [
        ('/jobs?city=&q=%20', None, ''),
        ('/jobs?q=software%20engineer', None, 'software engineer'),
        ('/jobs?q=intern', None, 'intern'),
        ('/jobs?q=analyst', None, 'analyst'),
        ('/jobs?q=%2E%2A', None, '.*'),
        ('/jobs?city=Pune&q=analyst', 'Pune', 'analyst'),
    ]
    expected_total = returned_total = empty = 0
    for path, city, fragment in routes:
        expected = expected_rows(rows, city=city, title_fragment=fragment)
        returned, _ = check(path, expected)
        expected_total += len(expected)
        returned_total += returned
        empty += not expected
    print(f'{len(routes)} search cases passed ({empty} exact empty arrays); '
          f'precision {returned_total}/{returned_total}, recall {returned_total}/{expected_total}')

    errors = [
        ('GET', '/data/jobs.json', 404), ('POST', '/jobs', 501),
        ('GET', '/jobs?city=Pune&city=Remote', 400), ('GET', '/jobs?q=a&q=b', 400),
        ('GET', '/jobs?q=%FF', 400), ('GET', '/jobs?' + urlencode({'q': 'a', **{
            str(i): 'x' for i in range(32)
        }}), 400),
    ]
    for method, path, status in errors:
        try:
            with client.open(Request(base_url + path, method=method), timeout=3) as response:
                raise AssertionError(f'{method} {path}: unexpected {response.status}')
        except HTTPError as error:
            with error:
                assert error.code == status, (method, path, error.code, status)
    print(f'{len(errors)} HTTP error-path checks passed')

    for path, city, fragment in (routes[0], routes[-1]):
        expected = expected_rows(rows, city=city, title_fragment=fragment)
        times = sorted(check(path, expected)[1] for _ in range(20))
        print(f'{path}: 20 exact repeats; p50 {median(times):.2f} ms, '
              f'p95 {times[18]:.2f} ms, max {times[-1]:.2f} ms')


if __name__ == '__main__':
    main(sys.argv[1])