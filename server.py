from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class HelloHandler(BaseHTTPRequestHandler):
    """Serve the hello greeting, /healthz and /version endpoints over HTTP."""
    def _respond(self, head_only=False):
        if self.path == "/version":
            body = b"1\n"
        elif self.path == "/healthz":
            body = b"ok\n"
        else:
            body = b"Hello from BooperNet!\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if not head_only:
            self.wfile.write(body)

    def do_GET(self):
        self._respond()

    def do_HEAD(self):
        self._respond(head_only=True)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), HelloHandler)
    print("Hello server listening on port 8000")
    server.serve_forever()
