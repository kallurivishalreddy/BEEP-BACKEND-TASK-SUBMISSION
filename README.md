# BEEP job feed — Backend track

A small Python backend for `data/jobs.json`, a fixture of 325 fictional postings.
The server uses only the standard library; `pytest` is needed for verification.

## Setup and run (Windows)

From the starter directory containing this README, using Python 3.10 or newer:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe -m jobfeed.server
```

The server loads the fixture at startup and listens on `127.0.0.1:8000`.
Use `--port 8001` to pick a different port and `Ctrl+C` to stop it.
In a second terminal:

```powershell
curl.exe 'http://127.0.0.1:8000/jobs?city=Pune&q=analyst'
```

## Search contract

- `GET /jobs` returns a JSON array of fresher-eligible postings. Optional `city`
  matches the normalized city (aliases included); `q` matches a literal title
  substring. Filters are case-insensitive, ANDed together, and blank values
  are ignored. No matches return `200` with `[]`.
- Duplicate `city` or `q` parameters, malformed percent escapes, and invalid
  percent-encoded UTF-8 return `400`. Unknown parameters are ignored, subject
  to the 32-field query limit. HTTP error responses use the server's default HTML format.
- Fresher eligibility means a minimum of at most one year; fresher and intern
  labels count as zero. Missing, null, and unspecified experience are excluded by default.
- Among matching postings with the same normalized company, title, and city,
  the first matching input record wins. URLs and other fields are preserved;
  only cities are canonicalized. Results are sorted newest first by ISO date,
  with ties in input order and undated records last.
- Python callers can use `search(jobs, city=None, role_contains=None,
  fresher_only=True)` and pass `fresher_only=False` to include all experience
  levels. This opt-out is not exposed over HTTP. `fresher_feed(jobs)` retains
  input order.

## Tests and live verification

```powershell
.\.venv\Scripts\python.exe -m pytest -q
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\verify.ps1
```

The verification script runs pytest (including held-out live checks), then launches
the real backend on a free loopback port, compares full JSON bodies to a dataset oracle,
checks error paths and repeated requests, prints local latency, and stops its
server process in `finally`. Use `-Python <path>` to select another interpreter.
The reported timings cover the HTTP round trip and body read, not JSON parsing.

This is a local development server for a fixed fixture, not a production
deployment. No database, external services, pagination, or full-text index are
needed for this dataset. See `ISSUE.md` for scope and `NOTES.md` for changes.
