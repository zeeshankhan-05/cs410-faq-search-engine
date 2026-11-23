# Suggested tutorial: 3–5 minutes

This is a suggested duration from the project handoff, not a verified course duration requirement. Record the working application and terminal, with readable text. Upload the finished video yourself to Illinois Media Space.

## Before recording

- Open the public repository and README.
- Open two terminals in the project directory. Increase terminal/browser text size.
- In terminal 1 run `python3 server.py`; open http://127.0.0.1:8000/.
- Use terminal 2 for evaluation and tests. Keep unrelated personal windows out of the recording.
- If port 8000 is busy, use `python3 server.py --port 8001` and the matching URL.

## Five reliable demonstration steps

### 1. Problem and collection — about 30 seconds

Show the README and a record in `data/faq.json`.

Suggested narration: “My project searches a fixed collection of 70 Python FAQ questions and short answers. It returns existing answers instead of generating new ones. The records are adapted from the official Python FAQs and link to the complete source sections.”

### 2. Successful search — about 45 seconds

Search `How do I fix an UnboundLocalError?` with BM25. The UnboundLocalError FAQ ranks first. Point out the answer, score, and source link. Open the source, then return to the search page.

Suggested narration: “I can ask a question, read a short matching answer, and follow the official source for full details. Scores are retrieval weights, not confidence probabilities.”

### 3. Compare methods — about 45 seconds

Search `What should a complete beginner read first?`. Submit with TF-IDF: the tutorial FAQ ranks third. Choose BM25 and submit again: it ranks first.

Suggested narration: “Both methods use the same text and tokenizer. Raw TF-IDF rewards term counts. BM25 limits the effect of repeated document terms and normalizes for document length. That helps this example, although it does not improve every query.”

Briefly show `search.py`: shared tokenizer, postings, IDF, and the two scoring branches. Explain lowercase tokens, stop words, indexing question plus answer, and scoring only matching postings. Mention `ln((N+1)/df)`, `k=1.2`, and `b=0.75`, following the supplied course conventions.

### 4. Measured evaluation — about 45–60 seconds

In terminal 2:

```bash
python3 evaluate.py
python3 -m unittest discover -s tests -v
```

Suggested narration: “I compare both methods on the same 20 manually authored queries, with one labeled relevant FAQ each. Both get mean Precision at five of 0.180, meaning the known answer is in the top five for 18 queries. Because there is only one known relevant answer, the maximum Precision at five here is 0.200. MRR is 0.725 for TF-IDF and 0.783 for BM25. MRR uses the full matched ranking. These results are limited by the small, manually authored benchmark. The 34 automated tests include scoring arithmetic and real HTTP requests.”

### 5. Failure and conclusion — about 45 seconds

Search `My text value needs to become an integer`. Explain that unrelated results appear and the labeled string-to-number FAQ is missing. Optionally search `zzyzxqq` to show the explicit no-match state.

Suggested narration: “Exact word matching can miss paraphrases and can retrieve answers with the wrong intent. This system has no semantic model or synonym expansion. I learned how indexing, TF-IDF, BM25, and relevance judgments affect ranked search. The repository includes commands, source attribution, evaluation output, and tests so the project can be reproduced.”

## After recording

- Watch the complete video: legible terminal, audible narration, both methods, results, and limitations.
- Upload to https://mediaspace.illinois.edu/ and copy its actual share URL.
- Check the video's access settings permit course staff to view it; do not assume a private owner's link is sufficient.
- Follow `FINAL_SUBMISSION.md` to update the existing TextData proposal. No video URL exists until you upload it.
