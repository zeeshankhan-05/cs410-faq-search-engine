# CS 410: FAQ / Q&A Search Engine

A small local search engine that takes a natural-language question and returns ranked existing questions and short answers from 70 Python FAQ entries. It compares raw TF-IDF and BM25 using the CS 410 course formulas. Built by Zeeshan Khan for CS 410, Fall 2026.

## Requirements and quick start

Python **3.9 or newer**, a terminal, and a browser for the optional web interface. Only the Python standard library is used: no pip install, API key, GPU, or cloud account is needed. Search, evaluation, and tests run offline once these files are available. External source links require internet access.

```bash
git clone https://github.com/zeeshankhan-05/cs410-faq-search-engine.git
cd cs410-faq-search-engine
python3 server.py
```

Open **http://127.0.0.1:8000/**. Enter a question, choose BM25 or TF-IDF, and press Search or Enter. Up to five results show question, answer, score, and an official source link. Stop with Ctrl+C. On Windows, substitute `py -3` for `python3` if needed.

Other commands, from the project directory:

```bash
python3 search.py "How do I fix an UnboundLocalError?" --method bm25 --limit 5
python3 search.py "What should a complete beginner read first?" --method tfidf
python3 search.py "My text value needs to become an integer" --method bm25
python3 evaluate.py
python3 -m unittest discover -s tests -v
```

The first query ranks the UnboundLocalError FAQ first. For the beginner query, the labeled tutorial FAQ ranks third with TF-IDF and first with BM25. The integer-conversion query is a failure: unrelated results are returned, while the labeled string-to-number FAQ is absent. An unknown query such as `zzyzxqq` returns a clear no-match message.

## Dataset and implementation

`data/faq.json` is a fixed, manually selected subset: 20 General, 20 Library, and 30 Programming FAQs. Questions and shortened answers are adapted from the [official Python FAQs](https://docs.python.org/3/faq/), not a complete crawl or full official answers. Each record has a stable ID, question, answer, section, and source URL pointing to the corresponding FAQ section. See [data provenance and license](DATA_SOURCE_AND_LICENSE.md).

The retrieval flow is:

1. Load the bundled JSON and concatenate each question and answer as one document.
2. Lowercase, keep ASCII letter/digit tokens with `[a-z0-9]+`, and remove the fixed stop-word set in `search.py`. Query and document preprocessing are identical.
3. Build an inverted index mapping each term to document IDs and raw occurrence counts. Store document lengths after preprocessing and their collection average.
4. Look up only matched terms' postings and accumulate scores for matching documents.
5. Sort by decreasing unrounded score, then increasing document ID for deterministic ties; return the requested top k. Display scores rounded to four decimals.

The index is rebuilt in memory at startup. There is no persistent database, network fetch, or exhaustive document scan per query. Sorting is over matched documents. For query terms with posting counts totaling P and M matched documents, scoring and sorting take roughly O(P + M log M).

## Ranking formulas

For an observed term `w`, let `N` be the document count, `df(w)` its document frequency, `tf=c(w,d)` its raw document count, `c(w,q)` its query count, `dl` its document's token length, and `avdl` the mean length.

```text
IDF(w) = ln((N + 1) / df(w))
TF-IDF(q,d) = sum_w c(w,q) * tf * IDF(w)
BM25(q,d) = sum_w c(w,q) * ((k + 1) * tf)
                         / (tf + k * (1 - b + b * dl / avdl)) * IDF(w)
k = 1.2; b = 0.75
```

Sums include matched query terms only. TF-IDF is the course's raw weighted sum, without cosine normalization. BM25 saturates document term frequency and normalizes for document length. Repeated query terms multiply their contribution. These formulas deliberately retain the supplied course conventions, including its IDF; parameters and tokenization were not tuned on the benchmark.

Blank, stop-word-only, and wholly unseen queries yield no matches. Nonpositive CLI limits return no results. The Python search API rejects invalid methods; argparse rejects them at the CLI. The web handler falls back to BM25 for an invalid method, limits query text to 300 characters, HTML-escapes displayed text and attributes, and binds only to localhost.

## Evaluation

The original 20 manually authored queries and their one labeled relevant FAQ each are unchanged. Both methods use the same final collection and queries.

| Method | Initial Precision@5 | Initial MRR | Final Precision@5 | Final MRR |
|---|---:|---:|---:|---:|
| TF-IDF | 0.180 | 0.725 | 0.180 | 0.725 |
| BM25 | 0.180 | 0.783 | 0.180 | 0.783 |

Both place the labeled answer in the top five for **18/20 queries**. With one known relevant document per query, Precision@5's maximum is **0.200**, not 1.000. MRR averages the reciprocal rank of the first labeled relevant result across the complete returned ranking; a missing answer contributes zero. It is not MRR@5.

These are exploratory results on a small author-created benchmark, not an independent held-out evaluation or evidence of general superiority. One answer was clarified during source review, so final corpus text differs slightly from the initial collection; the rounded aggregate results and first-relevant ranks stayed the same. See [EVALUATION.md](EVALUATION.md) for all judgments, examples, limitations, and reproducibility details.

## Verification

Run `python3 -m unittest discover -s tests -v` for all unit, CLI, and real localhost HTTP integration tests. Tests cover exact scoring, repeated terms, postings and lengths, stable ties, duplicate IDs, empty collections, no matches, metric arithmetic, HTML escaping, query limits, invalid methods, and 404 responses. No external network is used. The HTTP tests need permission to open a localhost port.

See [TEST_RESULTS.txt](TEST_RESULTS.txt) and [VERIFICATION.md](VERIFICATION.md) for measured results, tested Python versions, and browser checks. No external lint/type-check tools are configured or required.

## Files

```text
search.py                        Tokenizer, inverted index, ranking, CLI
server.py                        Local web form and request handler
evaluate.py                      Precision@5 and full-ranking MRR
data/faq.json                    70 bundled FAQ records
data/eval_queries.json           Original 20-query benchmark
tests/test_search.py             Original 13 tests
tests/test_edge_cases.py         Exact scoring, metrics, and edge cases
tests/test_http.py               Real localhost HTTP tests
README.md                        Setup, usage, and implementation
DATA_SOURCE_AND_LICENSE.md       Provenance, notices, adaptation details
PYTHON_LICENSE.txt               Complete upstream Python license text
EVALUATION.md                    Label audit, metrics, and error analysis
INITIAL_EVALUATION_RESULTS.txt   Preserved initial benchmark output
EVALUATION_RESULTS.txt           Final measured evaluation output
TEST_RESULTS.txt                 Captured test output
VERIFICATION.md                  Verification record and limitations
DEMO_SCRIPT.md                   Suggested 3–5 minute tutorial
FINAL_SUBMISSION.md              Exact video and TextData steps
PROGRESS_TEXTDATA.md             Historical Week 13 progress report
.gitignore                      Python caches and local environment files
```

## Troubleshooting and limitations

- **Port in use:** run `python3 server.py --port 8001` and open http://127.0.0.1:8001/.
- **Python command missing:** use `python3 --version`, `python --version`, or `py -3 --version` to identify Python 3.9+.
- **No matches or irrelevant matches:** try concrete FAQ keywords. Lexical matching has no stemming, synonym expansion, embeddings, or language understanding. Short common-word matches can be misleading.
- **Running from another directory:** use the script's path; data paths are relative to the source files, not your current directory.
- **Sandbox blocks HTTP tests/server:** allow localhost sockets. Search and evaluation still work without network access.
- **Scope:** ASCII tokenization can split identifiers and non-English text. Answers omit caveats, and judgments are incomplete. Scores are ranking weights, not probabilities. This standard-library server is for local demonstration.

The project includes no LLM, generated answers, external retrieval API, paid service, or public app deployment. The presentation and TextData update remain the author's final submission steps; see [FINAL_SUBMISSION.md](FINAL_SUBMISSION.md).

## Credits

Python FAQ material is copyright © 2001 Python Software Foundation; All Rights Reserved. See [PYTHON_LICENSE.txt](PYTHON_LICENSE.txt) and [DATA_SOURCE_AND_LICENSE.md](DATA_SOURCE_AND_LICENSE.md). The original prototype and its 20-query benchmark were supplied as existing project work; this completion pass retained the ranking approach and benchmark, clarified one answer, added section links and regression tests, and finished documentation. No blanket license for original project code is added; upstream data terms remain applicable.
