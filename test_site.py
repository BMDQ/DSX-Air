from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from unittest import TestCase
from urllib.error import HTTPError
from urllib.request import urlopen


class SiteTests(TestCase):
    @classmethod
    def setUpClass(cls):
        handler = partial(SimpleHTTPRequestHandler, directory="public")
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.addClassCleanup(server.server_close)
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        cls.addClassCleanup(thread.join)
        cls.addClassCleanup(server.shutdown)
        cls.url = f"http://127.0.0.1:{server.server_port}"

    def test_home(self):
        with urlopen(self.url + "/", timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertIn("<h1>DSX-Air</h1>", response.read().decode())

    def test_readme_is_private(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(self.url + "/README.md", timeout=5)
        self.assertEqual(error.exception.code, 404)
