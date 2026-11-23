"""Small TF-IDF and BM25 FAQ retrieval system for CS 410."""

import argparse
from collections import Counter, defaultdict
import json
import math
from pathlib import Path
import re

DATA_FILE = Path(__file__).parent / "data" / "faq.json"
STOP_WORDS = set("a an and are as at be been but by can do does for from had has have how i if in into is it its me my of on or our the their them there these they this to was were what when where which who why will with you your".split())


def tokenize(text):
    """Lowercase and keep simple word tokens, excluding common stop words."""
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP_WORDS]


def load_faqs(filename=DATA_FILE):
    with open(filename, encoding="utf-8") as f:
        return json.load(f)


class FAQSearch:
    def __init__(self, documents):
        self.documents = {d["id"]: d for d in documents}
        if len(self.documents) != len(documents):
            raise ValueError("Duplicate document IDs")

        self.index = defaultdict(dict)  # term -> {document ID: count}
        self.lengths = {}
        for doc in documents:
            doc_id = doc["id"]
            terms = tokenize(doc["question"] + " " + doc["answer"])
            counts = Counter(terms)
            self.lengths[doc_id] = len(terms)
            for word, count in counts.items():
                self.index[word][doc_id] = count
        self.avg_length = sum(self.lengths.values()) / max(len(self.lengths), 1)

    def search(self, question, method="bm25", limit=5):
        if method not in ("bm25", "tfidf"):
            raise ValueError("Method must be 'bm25' or 'tfidf'")
        if limit < 1:
            return []

        q_counts = Counter(tokenize(question))
        scores = defaultdict(float)
        n = len(self.documents)
        for word, q_count in q_counts.items():
            postings = self.index.get(word, {})
            if not postings:
                continue
            idf = math.log((n + 1) / len(postings))  # CS 410 Chapter 2 definition
            for doc_id, tf in postings.items():
                if method == "tfidf":
                    weight = tf * idf
                else:
                    k, b = 1.2, 0.75
                    length_ratio = self.lengths[doc_id] / self.avg_length
                    weight = ((k + 1) * tf / (tf + k * (1 - b + b * length_ratio))) * idf
                scores[doc_id] += q_count * weight

        ranked = sorted(scores, key=lambda doc_id: (-scores[doc_id], doc_id))
        return [dict(self.documents[doc_id], score=round(scores[doc_id], 4)) for doc_id in ranked[:limit]]


def main():
    parser = argparse.ArgumentParser(description="Search a collection of public Python FAQs")
    parser.add_argument("query", help="Question to search")
    parser.add_argument("--method", choices=["bm25", "tfidf"], default="bm25")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    engine = FAQSearch(load_faqs())
    hits = engine.search(args.query, args.method, args.limit)
    if not hits:
        print("No matching FAQs found. Try different keywords or a positive --limit.")
    for i, hit in enumerate(hits, start=1):
        print(f"{i}. {hit['question']} [score={hit['score']:.4f}]")
        print(f"   {hit['answer']}\n   Source: {hit['source']}\n")


if __name__ == "__main__":
    main()
