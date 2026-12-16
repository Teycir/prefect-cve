#!/usr/bin/env python3
"""Minimal listener for Prefect SSRF proof. Serves a unique secret and logs each hit."""
import json, os, sys, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(sys.argv[1])
LOG = sys.argv[2]
SECRET_FILE = sys.argv[3]

class H(BaseHTTPRequestHandler):
    def _handle(self):
        n = int(self.headers.get('Content-Length') or 0)
        body = self.rfile.read(n).decode('utf-8', 'replace') if n else ''
        secret = open(SECRET_FILE).read().strip()
        rec = {
            'time_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            'client': self.client_address[0],
            'method': self.command,
            'path': self.path,
            'headers': dict(self.headers),
            'body': body,
        }
        with open(LOG, 'a') as f:
            f.write(json.dumps(rec) + '\n')
        resp = json.dumps({'secret': secret, 'path': self.path}).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(resp)))
        self.end_headers()
        self.wfile.write(resp)
    do_GET = _handle
    do_POST = _handle
    do_PUT = _handle
    do_PATCH = _handle
    def log_message(self, *a):
        pass

BIND = sys.argv[4] if len(sys.argv) > 4 else '127.0.0.1'
ThreadingHTTPServer((BIND, PORT), H).serve_forever()
