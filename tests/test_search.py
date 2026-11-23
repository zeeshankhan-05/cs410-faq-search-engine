import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from evaluate import evaluate
from search import FAQSearch, load_faqs, tokenize
from server import render_page


class RetrievalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_faqs()
        cls.engine = FAQSearch(cls.data)

    def test_dataset_entries(self):
        self.assertEqual(len(self.data), 70)
        self.assertEqual(len(self.engine.documents), 70)
        self.assertTrue(all(d.get("question") and d.get("answer") and d.get("source") for d in self.data))

    def test_tokenizer(self):
        self.assertEqual(tokenize("Python, FILES 123!"), ["python", "files", "123"])

    def test_stopwords_are_removed(self):
        self.assertEqual(tokenize("the and of a"), [])

    def test_inverted_index_contains_terms(self):
        self.assertIn("unboundlocalerror", self.engine.index)
        self.assertIn("programming-045", self.engine.index["unboundlocalerror"])

    def test_tfidf_finds_relevant_document(self):
        results = self.engine.search("How do I convert a number to a string?", "tfidf")
        self.assertEqual(results[0]["id"], "programming-067")

    def test_bm25_finds_relevant_document(self):
        results = self.engine.search("Python PEP 8 style guide", "bm25")
        self.assertEqual(results[0]["id"], "programming-044")

    def test_no_match_returns_nothing(self):
        self.assertEqual(self.engine.search("zzyzxqq unknownxyz"), [])

    def test_empty_or_stopword_query_returns_nothing(self):
        self.assertEqual(self.engine.search(""), [])
        self.assertEqual(self.engine.search("the of"), [])

    def test_results_sorted_and_limited(self):
        found = self.engine.search("python module", "bm25", limit=3)
        self.assertLessEqual(len(found), 3)
        self.assertEqual([r["score"] for r in found], sorted([r["score"] for r in found], reverse=True))

    def test_bad_method(self):
        with self.assertRaises(ValueError):
            self.engine.search("python", "wrong")

    def test_small_illustrative_ranking(self):
        docs = [
            {"id": "1", "question": "apple banana", "answer": "apple", "source": "local"},
            {"id": "2", "question": "orange", "answer": "orange", "source": "local"},
        ]
        index = FAQSearch(docs)
        for method in ("tfidf", "bm25"):
            self.assertEqual(index.search("apple", method)[0]["id"], "1")

    def test_evaluation_metrics_are_in_valid_range(self):
        examples = json.loads((Path(__file__).resolve().parents[1] / "data/eval_queries.json").read_text())
        for method in ("tfidf", "bm25"):
            result = evaluate(self.engine, examples, method)
            self.assertGreaterEqual(result["mrr"], 0)
            self.assertLessEqual(result["mrr"], 1)
            self.assertGreaterEqual(result["precision_at_5"], 0)
            self.assertLessEqual(result["precision_at_5"], 1)

    def test_html_escapes_user_input(self):
        rendered = render_page('<script>alert("x")</script>', "bm25")
        self.assertNotIn('<script>', rendered)
        self.assertIn('&lt;script&gt;', rendered)


if __name__ == "__main__":
    unittest.main()
