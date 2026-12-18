"""Prueba las respuestas HTTP parciales por un servidor real en loopback."""
import functools
import http.client
import http.server
import tempfile
import threading
import unittest
from pathlib import Path
from servidor_local import LocalRangeHandler

class QuietHandler(LocalRangeHandler):
    def log_message(self, *_):
        pass

class LocalServerRangeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.body = bytes(range(256)) * 12
        (Path(self.tmp.name) / "video.mp4").write_bytes(self.body)
        (Path(self.tmp.name) / "index.html").write_text("OK", encoding="utf-8")
        handler = functools.partial(QuietHandler, directory=self.tmp.name)
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.worker = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.worker.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.worker.join()
        self.tmp.cleanup()

    def request(self, method="GET", path="/video.mp4", headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            conn.request(method, path, headers=headers or {})
            resp = conn.getresponse()
            return resp.status, dict(resp.getheaders()), resp.read()
        finally:
            conn.close()

    def test_partial(self):
        status, headers, body = self.request(headers={"Range": "bytes=128-255"})
        self.assertEqual(status, 206)
        self.assertEqual(headers["Content-Range"], "bytes 128-255/3072")
        self.assertEqual(headers["Content-Length"], "128")
        self.assertEqual(headers["Accept-Ranges"], "bytes")
        self.assertEqual(body, self.body[128:256])

    def test_suffix_and_open_ended(self):
        for value, expected in [("bytes=-27", self.body[-27:]), ("bytes=3050-", self.body[3050:]), ("bytes=3050-4000", self.body[3050:])]:
            with self.subTest(value=value):
                status, _, body = self.request(headers={"Range": value})
                self.assertEqual(status, 206)
                self.assertEqual(body, expected)

    def test_unsatisfied_and_multiple(self):
        status, headers, body = self.request(headers={"Range": "bytes=3072-"})
        self.assertEqual(status, 416)
        self.assertEqual(headers["Content-Range"], "bytes */3072")
        self.assertEqual(body, b"")
        status, _, body = self.request(headers={"Range": "bytes=0-2,10-12"})
        self.assertEqual((status, body), (200, self.body))

    def test_if_range_and_head(self):
        status, headers, body = self.request(method="HEAD")
        self.assertEqual(status, 200)
        self.assertEqual(headers["Accept-Ranges"], "bytes")
        self.assertEqual(headers["Content-Length"], "3072")
        self.assertEqual(body, b"")
        status, _, body = self.request(headers={"Range": "bytes=0-2", "If-Range": headers["Last-Modified"]})
        self.assertEqual((status, body), (206, self.body[:3]))
        status, _, body = self.request(headers={"Range": "bytes=0-2", "If-Range": '"otra-version"'})
        self.assertEqual((status, body), (200, self.body))

    def test_normal_get_and_html(self):
        status, _, body = self.request()
        self.assertEqual((status, body), (200, self.body))
        status, _, body = self.request(path="/")
        self.assertEqual((status, body), (200, b"OK"))

if __name__ == "__main__":
    unittest.main()
