# Verification record

Verified November 22, 2026. These checks apply to the finished bundled corpus and unchanged benchmark.

## Automated checks actually run

| Check | Observed result |
|---|---|
| Initial archive: `python3 -m unittest discover -s tests -v` | Original 13 tests passed |
| Initial archive: `python3 evaluate.py` | Reproduced supplied baseline |
| Final: `python3 -S -m unittest discover -s tests -v`, Python 3.9.6 | 34 tests passed |
| Final: same command, Python 3.15.2 | 34 tests passed |
| Final: `python3 -S evaluate.py` | TF-IDF P@5 0.180 / MRR 0.725; BM25 P@5 0.180 / MRR 0.783 |
| Python 3.9 grammar parsing and compilation | All six Python source/test files passed |
| Clean temporary copy, site packages disabled | 34 tests, evaluation, and 12 CLI smoke cases passed |
| Original benchmark integrity | Byte-for-byte identical to supplied archive; SHA-256 in EVALUATION.md |
| Source URLs | All three official FAQ pages downloaded successfully; all 70 exact fragment IDs found |

`-S` disables site packages. Normal documented commands do not require this option; it was used to check independence from installed third-party libraries. The clean-copy checks ran both methods with blank, stop-word-only, unknown, successful, ranking-comparison, and paraphrase-failure queries. The CLI was also invoked from outside the source directory in an automated test.

`TEST_RESULTS.txt` captures the full final suite output for Python 3.9.6 and 3.15.2. `EVALUATION_RESULTS.txt` captures final per-query ranks. `INITIAL_EVALUATION_RESULTS.txt` preserves the supplied initial output, whose values were independently reproduced before edits.

The suite includes six real HTTP integration tests. They bind an ephemeral port on 127.0.0.1 and verify content type/length, default and blank pages, both methods, source URLs, no matches, invalid-method fallback, escaping, 300-character query truncation, and 404 responses. Scoring tests independently calculate TF-IDF and BM25 values, including query frequency and document length normalization. Metric fixtures check rank six and missing results, not just numerical ranges.

## Browser checks actually performed

The local server was started with `python3 -u server.py --port 8000` and inspected in the browser:

- Initial page, search input, method selector, readable answer cards, and source links.
- UnboundLocalError question: expected FAQ ranked first with BM25.
- Beginner question: tutorial FAQ ranked third with TF-IDF and first with BM25.
- Enter-key form submission and Search-button submission.
- Unknown query: visible no-match message.
- Narrow mobile viewport: wrapped form/results and no horizontal document overflow (observed document width and scroll width both 375 CSS pixels).
- Official tutorial FAQ source section loaded successfully.

## Limits of verification

Python 3.9.6 and 3.15.2 were tested on macOS; Windows/Linux and every intermediate Python version were not separately tested. No external formatter, linter, or type checker is configured; none was installed just for this project. Syntax, behavior, and hand review were checked. This is not a full accessibility or security audit.

Runtime code uses only bundled files and the standard library. It makes no outbound external requests; HTTP tests use localhost. Clean-copy checks disabled site packages, but the machine's internet connection was not physically disconnected. Opening official source links requires internet access.

Video recording/upload, TextData edits/tags, course-staff grading status, and solo-project approval are user actions and have not been performed or claimed complete. Publication was verified through GitHub's anonymous repository API (`private=false`), anonymous recursive file listing (20 files), and anonymous raw README access at https://github.com/zeeshankhan-05/cs410-faq-search-engine . A fresh clone using `git -c credential.helper= clone https://github.com/zeeshankhan-05/cs410-faq-search-engine.git` passed all 34 tests on Python 3.9.6, reproduced the committed evaluation output exactly on Python 3.15.2, and returned the expected UnboundLocalError CLI result. The clone's Git status was clean. The latest commit ID is provided in the final handoff to avoid a self-referential commit value in this file.
