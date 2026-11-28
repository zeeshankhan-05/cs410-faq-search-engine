# CS 410 FAQ Search Engine video script

**Target about 4 minutes, with 3–5 minutes as a rehearsal range.** The supplied assignment instructions call for a software usage tutorial and give no duration or maximum. I couldn't independently verify the full Fall 2026 rubric. Check the course assignment page once before recording and follow any limits posted there.

Read the **Say** blocks aloud. The **Show** steps are cues for what to do on screen. Times mark when to start each section.

## Set up before recording

- Use Python 3.9 or newer. The project uses the standard library and needs no package installs.
- Open the [published repository and README](https://github.com/zeeshankhan-05/cs410-faq-search-engine#readme). Queue up `data/faq.json` at `programming-045`, `search.py` at `FAQSearch.__init__` and `search()`, and the first entry in `data/eval_queries.json`.
- Open two terminal tabs in your local project folder. In the first, run `python3 server.py` if the app isn't already running. Leave the server running and open [the search page](http://127.0.0.1:8000/). Begin with an empty query and BM25 selected. If port 8000 is occupied by something else, run `python3 server.py --port 8001` and open port 8001 instead.
- Leave the second terminal at a clean prompt in the same directory. Rehearse `python3 evaluate.py` and `python3 -m unittest discover -s tests -v` once. Set the terminal and browser zoom so the text is easy to read.
- Select the screen or recording area that includes your browser and terminal. On a Mac, press **Shift–Command–5**, choose a recording area, and select your microphone under **Options**. Use screen plus voice with the camera off unless the course rubric asks for a webcam. Close unrelated windows, silence notifications, and play back a 10-second test to check the mic and text. Keep this script on a second screen or outside the capture area if possible.

## 0:00 · Introduce the project

**Show.** Start on the repository README. Switch to `data/faq.json` and point to the question, answer, and source fields for `programming-045`.

**Say**

> Hi, I’m Zeeshan Khan. This is my CS 410 project, a search engine for Python frequently asked questions. You can enter a question and get up to five ranked results with short answers and links to the original documentation. The app uses a fixed collection of 70 FAQ entries and lets you compare two ranking methods, TF-IDF and BM25.

## 0:30 · Show a successful search

**Show.** Switch to the app, keep **BM25** selected, and submit `How do I fix an UnboundLocalError?`. Point at the first result, its score **5.6324**, and its answer. Click **Official Python FAQ**, pause on the matching section, then return to the search tab.

**Say**

> I’ll start with an error message. The FAQ about UnboundLocalError comes first. It explains that assigning to a variable inside a function can make it local, so reading it before assignment raises the error. The score is the ranking weight for this query. The source link takes me straight to the full explanation in the Python documentation.

## 1:10 · Compare the methods and show the code

**Show.** Enter `What should a complete beginner read first?`. Select **TF-IDF** and submit. Point out the Python tutorial at rank **3**. Select **BM25** and submit the same query again. Point out the tutorial at rank **1**. Switch to `search.py` and show the index-building loop, then the scoring and sorting inside `search()`.

**Say**

> With TF-IDF, the beginner tutorial is third. With BM25, it moves to first. Here’s how that happens. The app joins each question and answer, lowercases and tokenizes the text, and drops common words. The inverted index maps each term to the FAQ IDs that contain it and stores the count for each FAQ. A query uses the same tokenizer, so the app can look up each term directly.
>
> Term frequency counts occurrences within a FAQ. Inverse document frequency gives rarer terms more weight across the collection. TF-IDF gives the pipe FAQ credit for two occurrences of “read.” BM25 gives repeat occurrences diminishing returns and adjusts for document length. Here, that moves the shorter tutorial FAQ above the longer pipe FAQ. The app sums the matching term scores, sorts the results, and displays the first five when there are enough matches.

## 2:25 · Run the evaluation and tests

**Show.** Point to the beginner query and `general-009` in `data/eval_queries.json`. Switch to the second terminal and run both commands. Pause on the two metric lines before running the tests, then point to `Ran 34 tests` and `OK`.

```bash
python3 evaluate.py
python3 -m unittest discover -s tests -v
```

**Say**

> The evaluation runs both methods on the same 20 questions. Each question has one labeled FAQ. Both methods find it in the top five for 18 questions, giving a mean Precision at Five of point one eight zero. With one label, the most any query can get is one out of five.
>
> Mean Reciprocal Rank gives more credit for placing the labeled answer earlier. First place earns one and third place earns one third. TF-IDF scored point seven two five, and BM25 scored point seven eight three. That’s an advantage on this small benchmark. The 34 tests also check scoring, evaluation, and how the local web app responds.

## 3:25 · Show a limitation and close

**Show.** Switch back to the app and submit `My text value needs to become an integer` with **BM25**. Point at the top result about converting a number to a string. If you have time, submit `zzyzxqq` and show the no-match message. Finish on the README.

**Say**

> This last query shows a limitation. I want to convert a string to a number, but the leading result goes in the opposite direction. It shares words like “text” and “value,” while the intended FAQ uses wording like “string” and “number.” Both methods depend on word overlap, so they can miss a paraphrase. The repository has the setup instructions, source code, and evaluation so you can run the same demo yourself. Thanks for watching.

If you show `zzyzxqq`, add this sentence before the closing line.

> When none of the query terms appears in the index, the app shows a no-match message.

## After recording

1. Watch the exported video and confirm the search results, method switch, evaluation output, and narration are clear.
2. Upload the file in Illinois Media Space using **Add New → Media Upload**. A title such as **CS 410 Project Tutorial — FAQ Search Engine** works. Add a short description, wait for processing, and verify that course staff can play the shared video. [Illinois Media Space upload instructions](https://answers.uillinois.edu/illinois/59252)
3. Copy the actual video URL and use the paste-ready block in [FINAL_SUBMISSION.md](FINAL_SUBMISSION.md). Append the GitHub and video links to the existing TextData proposal. Once both links are saved, add `#report` alongside the existing tags, then reopen the entry and test both links.
