"""
Kirana10 Analytics Dashboard - Vercel Python serverless endpoint.
Serves cleaned data + chart JSON for the front-end.
"""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/api/health":
            payload = {"status": "ok", "project": "Kirana10 Analytics Challenge 2026 Round 1"}
        elif path == "/api/data":
            payload = {
                "status": "ok",
                "note": "Cleaned parquet files live in data/processed; full dashboard via Streamlit.",
            }
        else:
            payload = {"status": "ok", "endpoints": ["/api/health", "/api/data"]}
        body = json.dumps(payload).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass
