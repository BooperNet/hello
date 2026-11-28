import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DEFAULT_PORT = 8000


def get_port(environ=None):
    """Return the listen port from the PORT environment variable."""
    value = (os.environ if environ is None else environ).get("PORT")
    if not value:
        return DEFAULT_PORT
    try:
        port = int(value)
    except ValueError:
        raise SystemExit(f"Invalid PORT: {value!r}")
    if not 0 < port < 65536:
        raise SystemExit(f"Invalid PORT: {value!r}")
    return port


class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"Hello from BooperNet!\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = get_port()
    server = ThreadingHTTPServer(("0.0.0.0", port), HelloHandler)
    print(f"Hello server listening on port {port}")
    server.serve_forever()
