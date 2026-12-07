"""One possible answer. Try on your own before reading."""
import http.server
import json

from server import ITEMS, Handler as Starter

MAX_BODY = 10_000
MAX_NAME = 50


class Handler(Starter):
    timeout = 5  # a client that never sends its body is dropped

    def do_POST(self):
        if self.path != "/items":
            return self.refuse(404, "not found")
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size > MAX_BODY:
                return self.refuse(413, "body too large")
            if size <= 0:
                return self.refuse(400, "empty body")
            item = json.loads(self.rfile.read(size))
        except (ValueError, RecursionError):
            return self.refuse(400, "not valid JSON")
        name = item.get("name") if isinstance(item, dict) else None
        if not isinstance(name, str) or not 0 < len(name.strip()) <= MAX_NAME:
            return self.refuse(400, f"name: text of 1 to {MAX_NAME} characters")
        ITEMS.append(name.strip())
        self.send_json(201, {"saved": name.strip()})

    def refuse(self, status, message):
        self.close_connection = True
        self.send_json(status, {"error": message})


if __name__ == "__main__":
    print("http://127.0.0.1:8000  (Ctrl+C to stop)")
    http.server.ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
