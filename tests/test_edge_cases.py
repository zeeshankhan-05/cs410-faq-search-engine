"""Small, independently calculated fixtures for retrieval and evaluation."""

import json
import math
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from evaluate import evaluate
from search import FAQSearch, load_faqs
from server import render_page

ROOT = Path(__file__).resolve().parents[1]


def document(doc_id, text):
    return {"id": doc_id, "question": text, "answer": "", "source": "local"}


class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.engine = FAQSearch([
            document("a", "apple apple pear"),
            document("b", "apple peach"),
            document("c", "pear"),
        ])

    def test_postings_and_lengths(self):
        self.assertEqual(self.engine.index["apple"], {"a": 2, "b": 1})
        self.assertEqual(self.engine.index["pear"], {"a": 1, "c": 1})
        self.assertEqual(self.engine.lengths, {"a": 3, "b": 2, "c": 1})
        self.assertEqual(self.engine.avg_length, 2)

    def test_exact_tfidf_and_query_frequency(self):
        hits = self.engine.search("apple apple", "tfidf")
        # N=3, df=2; query count=2; document counts=2 and 1.
        self.assertEqual([h["id"] for h in hits], ["a", "b"])
        self.assertEqual(hits[0]["score"], round(4 * math.log(2), 4))
        self.assertEqual(hits[1]["score"], round(2 * math.log(2), 4))

    def test_exact_bm25_length_normalization(self):
        hits = self.engine.search("apple apple", "bm25")
        # a: dl/avdl=1.5, tf=2; b: dl/avdl=1, tf=1.
        expected_a = 2 * (4.4 / 3.65) * math.log(2)
        expected_b = 2 * math.log(2)
        self.assertEqual([h["id"] for h in hits], ["a", "b"])
        self.assertEqual(hits[0]["score"], round(expected_a, 4))
        self.assertEqual(hits[1]["score"], round(expected_b, 4))

    def test_ties_break_by_id_before_limiting(self):
        engine = FAQSearch([document("z", "apple"), document("a", "apple")])
        for method in ("tfidf", "bm25"):
            self.assertEqual([h["id"] for h in engine.search("apple", method)], ["a", "z"])
            self.assertEqual(engine.search("apple", method, 1)[0]["id"], "a")

    def test_empty_corpus_and_zero_token_documents(self):
        for docs in ([], [document("a", "the of")]):
            for method in ("tfidf", "bm25"):
                self.assertEqual(FAQSearch(docs).search("apple", method), [])

    def test_nonpositive_limits(self):
        for limit in (0, -1):
            self.assertEqual(self.engine.search("apple", limit=limit), [])

    def test_duplicate_ids_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            FAQSearch([document("a", "apple"), document("a", "pear")])

    def test_query_with_unknown_terms_keeps_known_matches(self):
        self.assertEqual(self.engine.search("apple zzyzxqq"), self.engine.search("apple"))

    def test_whitespace_page_is_initial_state(self):
        self.assertIn("Get started", render_page("   "))
        self.assertNotIn("No matching", render_page("   "))

    def test_result_fields_are_escaped(self):
        docs = [{"id": "a", "question": 'apple <script>bad</script>',
                 "answer": '<img src=x onerror="bad">',
                 "source": 'https://example.org/?a="&b=<x>'}]
        with patch("server.ENGINE", FAQSearch(docs)):
            page = render_page("apple")
        self.assertNotIn("<script>", page)
        self.assertNotIn("<img", page)
        self.assertIn("&lt;img", page)
        self.assertIn("&quot;&amp;b=&lt;x&gt;", page)

    def test_cli_no_results_and_invalid_method(self):
        result = subprocess.run([sys.executable, str(ROOT / "search.py"), "zzyzxqq"],
                                capture_output=True, text=True, check=True, cwd=ROOT.parent)
        self.assertIn("No matching FAQs", result.stdout)
        result = subprocess.run([sys.executable, str(ROOT / "search.py"), "apple",
                                 "--method", "wrong"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)


class EvaluationTests(unittest.TestCase):
    def test_exact_metrics_include_rank_beyond_five_and_no_match(self):
        class FixedRanking:
            documents = dict.fromkeys("abcdef")

            def search(self, question, method, limit):
                return [] if question == "missing" else [{"id": i} for i in "abcdef"]

        examples = [{"query": "first", "relevant_ids": ["a"]},
                    {"query": "sixth", "relevant_ids": ["f"]},
                    {"query": "missing", "relevant_ids": ["a"]}]
        result = evaluate(FixedRanking(), examples, "bm25")
        self.assertAlmostEqual(result["precision_at_5"], 1 / 15)
        self.assertAlmostEqual(result["mrr"], (1 + 1 / 6) / 3)
        self.assertEqual([d[1] for d in result["details"]], [1, 6, None])

    def test_precision_uses_five_even_with_short_results(self):
        engine = FAQSearch([document("a", "apple"), document("b", "apple")])
        result = evaluate(engine, [{"query": "apple", "relevant_ids": ["a", "b"]}], "tfidf")
        self.assertEqual(result["precision_at_5"], 0.4)
        self.assertEqual(result["mrr"], 1)

    def test_invalid_judgments_and_empty_set_rejected(self):
        engine = FAQSearch([document("a", "apple")])
        for examples in ([], [{"query": "apple", "relevant_ids": []}],
                         [{"query": "apple", "relevant_ids": ["missing"]}]):
            with self.assertRaises(ValueError):
                evaluate(engine, examples, "bm25")

    def test_benchmark_ids_and_dataset_schema(self):
        docs = load_faqs()
        examples = json.loads((ROOT / "data/eval_queries.json").read_text())
        self.assertEqual(len(examples), 20)
        ids = {d["id"] for d in docs}
        for example in examples:
            self.assertEqual(len(example["relevant_ids"]), 1)
            self.assertLessEqual(set(example["relevant_ids"]), ids)
        for doc in docs:
            self.assertTrue(all(isinstance(doc[key], str) and doc[key].strip()
                                for key in ("id", "question", "answer", "source", "section")))
            self.assertTrue(doc["source"].startswith("https://docs.python.org/3/faq/"))
            self.assertIn("#", doc["source"])


if __name__ == "__main__":
    unittest.main()
