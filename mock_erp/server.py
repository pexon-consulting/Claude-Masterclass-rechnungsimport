"""Fictitious ERP import endpoint for the A3 hand-over exercise (standard library only).

POST /import with a JSON body stores the body in mock_erp/eingang/ and answers 201.
GET /health answers 200. Start: python mock_erp/server.py (port 8765, localhost only).
"""
import json
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

INBOX = Path(__file__).with_name('eingang')
PORT = 8765
REQUIRED = {'lieferant', 'belegnr', 'belegdatum', 'netto', 'ust', 'brutto'}


class Handler(BaseHTTPRequestHandler):
    def _answer(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/health':
            self._answer(200, {'status': 'ok'})
        else:
            self._answer(404, {'fehler': 'unbekannter Pfad'})

    def do_POST(self):
        if self.path != '/import':
            self._answer(404, {'fehler': 'unbekannter Pfad'})
            return
        length = int(self.headers.get('Content-Length', 0))
        try:
            record = json.loads(self.rfile.read(length))
        except json.JSONDecodeError:
            self._answer(400, {'fehler': 'kein gültiges JSON'})
            return
        if not isinstance(record, dict):
            self._answer(400, {'fehler': 'erwartet wird ein JSON-Objekt'})
            return
        missing = sorted(REQUIRED - set(record))
        if missing:
            self._answer(422, {'fehler': 'Pflichtfelder fehlen', 'felder': missing})
            return
        INBOX.mkdir(exist_ok=True)
        safe_no = ''.join(c for c in str(record['belegnr']) if c.isalnum() or c in '-_')
        name = f'{datetime.now():%Y%m%d-%H%M%S-%f}_{safe_no}.json'
        (INBOX / name).write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
        self._answer(201, {'gespeichert': name})


if __name__ == '__main__':
    print(f'Mock-ERP auf http://localhost:{PORT} (Strg+C beendet)')
    HTTPServer(('127.0.0.1', PORT), Handler).serve_forever()
