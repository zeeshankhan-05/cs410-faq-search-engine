"""Exercise the real request handler on an ephemeral localhost port."""

from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from pathlib import Path
import sys
from threading import Thread
import unittest
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from server import SearchHandler


class QuietHandler(SearchHandler):
    def log_message(self, format, *args):
        pass


class HTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def get(self, path="/"):
        connection = HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            connection.request("GET", path)
            response = connection.getresponse()
            body = response.read()
            if response.status == 200:
                self.assertEqual(response.getheader("Content-Type"), "text/html; charset=utf-8")
                self.assertEqual(int(response.getheader("Content-Length")), len(body))
            return response.status, body.decode("utf-8")
        finally:
            connection.close()

    def test_home_and_blank_query(self):
        for path in ("/", "/?q=", "/?q=+++"):
            status, page = self.get(path)
            self.assertEqual(status, 200)
            self.assertIn("Get started", page)
            self.assertNotIn("<article>", page)

    def test_both_methods_and_source_links(self):
        for method in ("tfidf", "bm25"):
            status, page = self.get("/?" + urlencode({"q": "UnboundLocalError", "method": method}))
            self.assertEqual(status, 200)
            self.assertIn("Why am I getting an UnboundLocalError", page)
            self.assertIn(f'value="{method}" selected', page)
            self.assertIn("#why-am-i-getting-an-unboundlocalerror", page)
            self.assertIn('rel="noopener noreferrer"', page)

    def test_stopwords_and_unknown_query(self):
        for query in ("the of", "zzyzxqq"):
            status, page = self.get("/?" + urlencode({"q": query}))
            self.assertEqual(status, 200)
            self.assertIn("No matching FAQs", page)
            self.assertNotIn("<article>", page)

    def test_bad_method_falls_back_to_bm25(self):
        status, page = self.get("/?q=python&method=wrong")
        self.assertEqual(status, 200)
        self.assertIn('value="bm25" selected', page)
        self.assertEqual(page.count("<article>"), 5)

    def test_input_escaping_and_query_limit(self):
        query = '<script>alert("x")</script>'
        status, page = self.get("/?" + urlencode({"q": query}))
        self.assertEqual(status, 200)
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;", page)
        status, page = self.get("/?q=" + "z" * 400)
        self.assertEqual(status, 200)
        self.assertIn('value="' + "z" * 300 + '"', page)
        self.assertNotIn("z" * 301, page)

    def test_unknown_path_returns_404(self):
        self.assertEqual(self.get("/missing")[0], 404)


if __name__ == "__main__":
    unittest.main()
