"""
Small browser interface for the basic chatbot.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

from chatbot import get_reply


ROOT = Path(__file__).resolve().parent
INDEX_FILE = ROOT / "index.html"


class ChatHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = unquote(self.path.split("?", 1)[0])
        if path not in ("", "/"):
            self.send_error(404)
            return

        try:
            content = INDEX_FILE.read_bytes()
        except FileNotFoundError:
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        path = unquote(self.path.split("?", 1)[0])
        if path != "/api/chat":
            self.send_error(404)
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(content_length))
            message = payload.get("message", "")
            reply, should_exit = get_reply(message)
            response = json.dumps({"reply": reply, "shouldExit": should_exit}).encode("utf-8")
        except (json.JSONDecodeError, UnicodeDecodeError, AttributeError):
            response = json.dumps(
                {"reply": "Please send a valid chat message.", "shouldExit": False}
            ).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8765), ChatHandler)
    print("Chatbot running at http://127.0.0.1:8765")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
