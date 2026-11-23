"""Evaluate ranking with Precision@5 and Mean Reciprocal Rank (CS 410 Ch. 3)."""

import json
from pathlib import Path
from search import FAQSearch, load_faqs

QUERY_FILE = Path(__file__).parent / "data" / "eval_queries.json"


def evaluate(engine, examples, method):
    if not examples:
        raise ValueError("No evaluation examples")
    if method not in ("bm25", "tfidf"):
        raise ValueError("Method must be 'bm25' or 'tfidf'")
    precision_total = 0.0
    rr_total = 0.0
    details = []
    for ex in examples:
        relevant = set(ex["relevant_ids"])
        if not relevant:
            raise ValueError("Each evaluation query needs a relevant document ID")
        if not relevant <= engine.documents.keys():
            raise ValueError("Unknown relevance ID in evaluation set")
        ranked = engine.search(ex["query"], method, len(engine.documents))
        ids = [r["id"] for r in ranked]
        p5 = len(relevant.intersection(ids[:5])) / 5
        rank = next((i for i, doc_id in enumerate(ids, 1) if doc_id in relevant), None)
        rr = 1 / rank if rank else 0
        precision_total += p5
        rr_total += rr
        details.append((ex["query"], rank, p5, rr))
    return {"precision_at_5": precision_total / len(examples),
            "mrr": rr_total / len(examples), "details": details}


def main():
    examples = json.loads(QUERY_FILE.read_text(encoding="utf-8"))
    engine = FAQSearch(load_faqs())
    doc_ids = set(engine.documents)
    print(f"Evaluated {len(examples)} test queries on {len(doc_ids)} FAQ entries.\n")
    for method in ("tfidf", "bm25"):
        r = evaluate(engine, examples, method)
        print(f"{method.upper():5} Precision@5={r['precision_at_5']:.3f} | MRR={r['mrr']:.3f}")
        print("  Query / first relevant rank")
        for q, rank, *_ in r["details"]:
            print(f"  {str(rank or '-'):>2}  {q}")
        print()


if __name__ == "__main__":
    main()
