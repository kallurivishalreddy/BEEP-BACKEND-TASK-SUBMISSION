"""Run the local backend with python -m jobfeed.server."""
import argparse
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs

from .feed import load, search


class JobsHandler(BaseHTTPRequestHandler):
    timeout = 5

    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path != "/jobs":
            self.send_error(404)
            return

        try:
            if re.search(r"%(?![0-9A-Fa-f]{2})", query):
                raise ValueError("Malformed percent escape")
            params = parse_qs(query, keep_blank_values=True, errors="strict", max_num_fields=32)
        except ValueError:
            self.send_error(400, "Invalid query string")
            return
        city, role = params.get("city", [None]), params.get("q", [None])
        if len(city) != 1 or len(role) != 1:
            self.send_error(400, "Specify city and q at most once each")
            return

        body = json.dumps(search(self.server.jobs, city[0], role[0])).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000, help="loopback port (0 picks a free port)")
    args = parser.parse_args()
    jobs = load(Path(__file__).resolve().parents[1] / "data" / "jobs.json")
    # ponytail: local development server only; use a production HTTP server before public exposure.
    with HTTPServer(("127.0.0.1", args.port), JobsHandler) as server:
        server.jobs = jobs
        print(f"Listening on http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()