# Evaluation and relevance review

## Protocol and integrity

Run `python3 evaluate.py` from the project directory. It evaluates both methods against the same bundled collection and the original 20 author-created queries. Each query has one known relevant FAQ ID. The prototype supplied these queries as manually written rephrasings; independent annotators or a documented blind labeling procedure were not supplied. The completion review checked each labeled answer against the question and official source. All 20 judgments are reasonable for this small exercise, with the list/array interpretation noted below. No labels or query text changed.

SHA-256 of the unchanged `data/eval_queries.json`:

```text
dcbffb300d941b08989f4e85b0a309351a939bc2a9c32044c7f9f4f99dd7e4ee
```

No tokenizer/parameter tuning, training, synonym expansion, or development set was used. The initial benchmark was already visible during development, so it is not an untouched, independent held-out test. The one corpus correction was source-driven, not an attempt to improve a query score. Source URLs are not indexed. See [data provenance and license](DATA_SOURCE_AND_LICENSE.md) for the change.

## Metrics and measured results

For each query, Precision@5 = number of labeled relevant IDs in the first five results / 5. The denominator stays five even when fewer results match. With exactly one known relevant ID, its maximum is 0.200. Mean Precision@5 of 0.180 corresponds to 18 of 20 queries finding the known answer in the top five; it does not mean all remaining results were judged irrelevant.

Reciprocal rank = 1 / rank of the first labeled relevant result; zero if none is returned. MRR averages this over all queries, including failures. Evaluation requests the entire matched ranking, so a result at rank 12 contributes 1/12 even though it is outside the web interface's top five. This is full-ranking MRR, not MRR@5. Unmatched documents are not artificially appended to the ranking.

| Version | Method | Mean Precision@5 | MRR | Known answer in top five |
|---|---|---:|---:|---:|
| Initial | TF-IDF | 0.180 | 0.725 | 18/20 |
| Initial | BM25 | 0.180 | 0.783 | 18/20 |
| Final | TF-IDF | 0.180 | 0.725 | 18/20 |
| Final | BM25 | 0.180 | 0.783 | 18/20 |

Run `python3 evaluate.py` to reproduce the final output, including every first-relevant rank. All first-relevant ranks and rounded aggregate metrics are unchanged after correcting `library-037`. Individual scores can change because document lengths and term statistics can change.

## Examples and limitations

- **Success:** `How do I fix an UnboundLocalError?` ranks `programming-045` first with both methods. This demonstration query is outside the benchmark and is not counted in its metrics.
- **BM25 improvement:** `What should a complete beginner read first?` has the tutorial FAQ (`general-009`) at rank 3 with TF-IDF and rank 1 with BM25. TF-IDF puts the pipe/os.read FAQ first because of lexical overlap with “read”.
- **TF-IDF improvement:** `Where are the Python release version numbers explained?` has `general-006` at rank 1 with TF-IDF and rank 2 with BM25. BM25 is not better on every query.
- **Outside the top five:** source-code download query has `general-007` at rank 12 for both methods.
- **Failure:** `My text value needs to become an integer` misses `programming-066` completely in both rankings. It still returns other documents, including the opposite number-to-string conversion. Shared words alone do not capture intent or singular/plural variation.

BM25 has higher MRR on this benchmark, with equal Precision@5. Twenty author-created queries, one incomplete judgment per query, a narrow corpus, visible evaluation cases, and no independent relevance assessment limit generalization. The project demonstrates ranked lexical retrieval and evaluation, not general question answering.

## All 20 relevance judgments

| # | Original query | Relevant ID | Why the answer addresses it |
|---:|---|---|---|
| 1 | What should a complete beginner read first? | `general-009` | Points beginners to tutorials and books. |
| 2 | Where do I file a bug with CPython? | `general-012` | Identifies the CPython issue tracker for reports and patches. |
| 3 | Why is the language named after a snake? | `general-016` | Explains the Monty Python origin, correcting the snake premise. |
| 4 | Where are the Python release version numbers explained? | `general-006` | Explains major, minor, and micro release numbers. |
| 5 | Where can I download Python's implementation code? | `general-007` | Names the official source downloads and CPython repository. |
| 6 | How can I make a shell script runnable on Linux? | `library-023` | Explains executable permissions and the interpreter shebang. |
| 7 | Which library copies one file to another? | `library-033` | Identifies shutil functions for copying files. |
| 8 | Which Python module helps me test code? | `library-026` | Identifies unittest and doctest. |
| 9 | How to send an email using SMTP? | `library-039` | Identifies smtplib and SMTP. |
| 10 | How can I use a pool of worker threads? | `library-030` | Identifies ThreadPoolExecutor or a worker queue. |
| 11 | How do I open a port over serial RS232? | `library-036` | Identifies pyserial for serial-port access. |
| 12 | How can I debug by stepping through breakpoints? | `programming-041` | Identifies pdb and breakpoint-based debugging. |
| 13 | Where do I read the Python style conventions? | `programming-044` | Identifies PEP 8. |
| 14 | Why does a loop closure always use its last value? | `programming-047` | Explains late-bound loop variables in closures. |
| 15 | A mutable dictionary default is reused on another call | `programming-050` | Explains mutable default arguments being reused across calls. |
| 16 | Why did editing one array change the other? | `programming-053` | Explains two names referencing the same list; “array” is interpreted as a list here. |
| 17 | What is the difference between parameter and argument? | `programming-052` | Distinguishes definition parameters from supplied arguments. |
| 18 | My text value needs to become an integer | `programming-066` | Identifies int(string) and float(string). |
| 19 | Can I edit a string character directly? | `programming-068` | Explains string immutability and constructing a new string. |
| 20 | How can I see the methods an instance has? | `programming-057` | Identifies dir(object) for method/attribute names. |
