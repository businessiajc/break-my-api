"""Starter server. It works for a polite client. Make it survive the others."""
import http.server
import json

ITEMS = []


class Handler(http.server.BaseHTTPRequestHandler):
    def send_json(self, status, obj):
        data = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/items":
            self.send_json(200, ITEMS)
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self):
        size = int(self.headers["Content-Length"])
        item = json.loads(self.rfile.read(size))
        ITEMS.append(item["name"])
        self.send_json(201, {"saved": item["name"]})


if __name__ == "__main__":
    print("http://127.0.0.1:8000  (Ctrl+C to stop)")
    http.server.ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
