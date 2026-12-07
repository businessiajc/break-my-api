"""Checks the repository itself: the solution passes everything, the starter does not."""
import http.server
import threading

import attack
import server
import solution


def score(handler):
    handler.log_message = lambda *a: None
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    s.handle_error = lambda *a: None
    threading.Thread(target=s.serve_forever, daemon=True).start()
    try:
        return attack.run(s.server_address[1])
    finally:
        s.shutdown()
        s.server_close()


if __name__ == "__main__":
    print("--- starter")
    p, t = score(server.Handler)
    assert p < t
    server.ITEMS.clear()
    print("--- solution")
    p2, t2 = score(solution.Handler)
    assert p2 == t2
