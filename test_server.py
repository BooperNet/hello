"""Tests for the hello service."""

import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.request import Request, urlopen

from server import HelloHandler


class HelloTest(unittest.TestCase):
    """Tests for the hello HTTP server."""

    def test_says_hello(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), HelloHandler)
        self.addCleanup(server.server_close)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.shutdown)
        with urlopen(f"http://127.0.0.1:{server.server_port}/", timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.read(), b"Hello from BooperNet!\n")

    def test_healthz(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), HelloHandler)
        self.addCleanup(server.server_close)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}/healthz"
        with urlopen(url, timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.read(), b"ok\n")

    def test_head_healthz(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), HelloHandler)
        self.addCleanup(server.server_close)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}/healthz"
        with urlopen(url, timeout=5) as get:
            get_headers = {k: v for k, v in get.getheaders() if k != "Date"}
        with urlopen(Request(url, method="HEAD"), timeout=5) as response:
            self.assertEqual(response.status, 200)
            headers = {k: v for k, v in response.getheaders() if k != "Date"}
            self.assertEqual(headers, get_headers)
            self.assertEqual(response.read(), b"")

    def test_version(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), HelloHandler)
        self.addCleanup(server.server_close)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}/version"
        with urlopen(url, timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.read(), b"1\n")


if __name__ == "__main__":
    unittest.main()
