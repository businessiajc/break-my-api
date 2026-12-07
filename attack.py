"""Send awkward requests to YOUR local server and score the answers.

    python attack.py            # server on port 8000
    python attack.py 5000       # another local port

It only talks to 127.0.0.1.
"""
import http.client
import json
import sys

HOST = "127.0.0.1"


def ask(port, method, path, body=None, length=None):
    """Return (status, body). status is None when the server gave no HTTP answer."""
    c = http.client.HTTPConnection(HOST, port, timeout=3)
    try:
        c.putrequest(method, path)
        if body is not None:
            c.putheader("Content-Length", str(len(body)) if length is None else length)
        c.endheaders(body)
        r = c.getresponse()
        return r.status, r.read()
    except (OSError, http.client.HTTPException):
        return None, b""
    finally:
        c.close()


def items(port):
    status, body = ask(port, "GET", "/items")
    try:
        data = json.loads(body)
    except ValueError:
        return None
    return data if status == 200 and isinstance(data, list) else None


# (label, keyword arguments for the POST, accepted status codes)
CASES = [
    ("a good request", {"body": b'{"name": "Ana"}'}, {201}),
    ("missing brace", {"body": b'{"name": "Ana"'}, {400}),
    ("keys without quotes", {"body": b"{name: Ana}"}, {400}),
    ("empty body", {"body": b""}, {400}),
    ("a list, not an object", {"body": b'["Ana"]'}, {400}),
    ("wrong field name", {"body": b'{"nom": "Ana"}'}, {400}),
    ("a number as name", {"body": b'{"name": 42}'}, {400}),
    ("only spaces", {"body": b'{"name": "   "}'}, {400}),
    ("name of 5,000 characters", {"body": json.dumps({"name": "a" * 5000}).encode()}, {400, 422}),
    ("not UTF-8", {"body": b"\xff\xfe\xfa"}, {400}),
    ("length is not a number", {"body": b"{}", "length": "abc"}, {400}),
    ("announces 50 MB", {"body": b"", "length": "50000000"}, {413}),
]


def run(port):
    if items(port) is None:
        sys.exit(f"No JSON list on GET http://{HOST}:{port}/items. Is your server running?")
    passed = 0
    for label, kwargs, wanted in CASES:
        before = items(port)
        status, _ = ask(port, "POST", "/items", **kwargs)
        after = items(port)
        saved = before is not None and after is not None and len(after) > len(before)
        ok = status in wanted and saved == (wanted == {201})
        passed += ok
        got = "no answer" if status is None else str(status)
        if saved and wanted != {201}:
            got += " and SAVED it"
        print(f"{'PASS' if ok else 'FAIL'}  {label:<26} got {got}")
    status, _ = ask(port, "GET", "/nothing")
    passed += status == 404
    print(f"{'PASS' if status == 404 else 'FAIL'}  {'unknown path':<26} got {status}")
    total = len(CASES) + 1
    print(f"\nScore: {passed}/{total}")
    return passed, total


if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 8000)
