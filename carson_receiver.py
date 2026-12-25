import json
import sys
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer

# The address is supplied when we start the programme.
host = sys.argv[1]
port = 8765
data_file = Path(__file__).resolve().parent / "carson_incoming.jsonl"

class Receiver(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/health":
            self.send_error(404)
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Carson receiver ready\n")

    def do_POST(self):
        if self.path != "/carson":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            print("Message size:", length, flush=True)

            if not 0 < length <= 16384:
                raise ValueError("Invalid message size")

            raw = self.rfile.read(length)
            print("Incoming message:", raw, flush=True)
            message = json.loads(raw)

            if (not isinstance(message, dict)
                or message.get("nickname") != "carson-enviro-urban"
                or not isinstance(message.get("timestamp"), str)
                or not isinstance(message.get("readings"), dict)):
                raise ValueError("Not a Carson reading")
        except (ValueError, UnicodeError):
            self.send_error(400, "Invalid reading")
            return

        try:
            with data_file.open("a", encoding="utf-8") as file:
                file.write(json.dumps(message) + "\n")
        except OSError:
            self.send_error(500, "Could not save reading")
            return

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK\n")
        print("Saved reading:", message["timestamp"], flush=True)

print(f"Carson receiver listening on {host}:{port}", flush=True)
HTTPServer((host, port), Receiver).serve_forever()
