# CS 410 FAQ Search Engine video script

**Target about 4 minutes, with 3–5 minutes as a rehearsal range.** The supplied assignment instructions call for a software usage tutorial and give no duration or maximum. I couldn't independently verify the full Fall 2026 rubric. Check the course assignment page once before recording and follow any limits posted there.

Start recording on the repository README. Read the quoted lines aloud and pause at each **Action** cue to do it silently. The next quote tells you what to say once the screen is ready.

## Set up before recording

- Use Python 3.9 or newer. The project uses the standard library and needs no package installs.
- Open the [published repository and README](https://github.com/zeeshankhan-05/cs410-faq-search-engine#readme). Open [`search.py`](search.py#L30) in a separate tab with line numbers visible. That is the only code file you need to show.
- Open two terminal tabs in your local project folder. In the first, run `python3 server.py` if the app isn't already running. Leave the server running and open [the search page](http://127.0.0.1:8000/). Begin with an empty query and BM25 selected. If port 8000 is occupied by something else, run `python3 server.py --port 8001` and open port 8001 instead.
- Leave the second terminal at a clean prompt in the same directory. Rehearse `python3 evaluate.py` and `python3 -m unittest discover -s tests -v` once. Set the terminal and browser zoom so the text is easy to read.
- Select the screen or recording area that includes your browser and terminal. On a Mac, press **Shift–Command–5**, choose a recording area, and select your microphone under **Options**. Use screen plus voice with the camera off unless the course rubric asks for a webcam. Close unrelated windows, silence notifications, and play back a 10-second test to check the mic and text. Keep this script on a second screen or outside the capture area if possible.

## 0:00 · Introduce the project

> Hi, I’m Zeeshan Khan. This is my CS 410 project, a search engine for 70 Python FAQs. You can enter a question and get up to five ranked results, each with a short answer and a link to the original documentation. Let’s try it with a Python error.

**Action.** Switch to the local app. Keep **BM25** selected, type `How do I fix an UnboundLocalError?`, and click **Search**.

## 0:30 · Show a successful search

> The FAQ about UnboundLocalError comes first. It explains that assigning to a variable inside a function can make it local, so reading it before assignment raises this error.

**Action.** Point to **Score: 5.6324** on the first card, then move the pointer to **Official Python FAQ**.

> This score is the weight BM25 uses to order the results for this query. If I want the full explanation and code examples, I can open the official source.

**Action.** Click the first card’s **Official Python FAQ** link. Pause on the matching section, then return to the app.

> Now I’ll search for a beginner resource and compare the two ranking methods on the same question.

**Action.** Type `What should a complete beginner read first?`, select **TF-IDF**, and click **Search**. Point to the tutorial FAQ in the third card.

## 1:10 · Compare the methods and show the code

> With TF-IDF, the Python tutorial comes in third. The first result is about reading from a pipe. Let’s run that same question with BM25.

**Action.** Leave the query as written. Change the dropdown to **BM25**, click **Search**, and point to the tutorial FAQ in the first card.

> With BM25, the tutorial moves to first. Both methods start from the same index. Here’s where it’s built.

**Action.** Switch to [`search.py`, lines 30–39](search.py#L30-L39). Point to lines **34–38**, from `terms = tokenize(...)` to `self.index[word][doc_id] = count`.

> The app combines each FAQ’s question and answer, lowercases the text, and drops common words. The inverted index stores which FAQ IDs contain each term and how many times the term occurs in each FAQ.

**Action.** Scroll to [lines 47–65](search.py#L47-L65). Point to the query lookup at **47–54**, then the two scoring branches at **56–62**.

> The query goes through the same tokenizer. The app looks up its terms in the index and gives rarer words more weight. TF-IDF gives the pipe FAQ credit for two occurrences of “read.” BM25 gives repeated words diminishing returns and adjusts for document length. That moves the shorter tutorial FAQ ahead in this example.

**Action.** Point to the sort and slice at **64–65**. Keep those two lines on screen while you read the next sentence.

> Finally, the app sorts the matches by score and takes up to five for the results page. Now let’s see how the two methods compare on more than one query.

## 2:25 · Run the evaluation and tests

**Action.** Switch to your second terminal in the project directory. Run this command and wait for output.

```bash
python3 evaluate.py
```

**Action.** Scroll to the top of the output. Point to **Evaluated 20 test queries on 70 FAQ entries** and the **TFIDF** summary line. Then scroll to the **BM25** summary line. You can leave the pointer on the summary lines and skip the individual query rows.

> Each of the 20 evaluation questions has one labeled FAQ. Both methods find that FAQ in the top five for 18 questions. That gives each a mean Precision at Five of point one eight zero. With one labeled answer per question, the most any one query can earn is one out of five.

**Action.** Point to **MRR=0.783** on the BM25 line. If you want to show both MRR values together, run this short output view.

```bash
python3 evaluate.py | grep 'Precision@5'
```

> Mean Reciprocal Rank rewards putting the labeled answer earlier. Rank one earns one, and rank three earns one third. TF-IDF scored point seven two five, and BM25 scored point seven eight three on this benchmark.

**Action.** Run the test suite. Let the list scroll by and point to the last two lines, **Ran 34 tests** and **OK**.

```bash
python3 -m unittest discover -s tests -v
```

> All 34 tests passed. They check the ranking formulas, the evaluation metrics, and how the local web app responds.

## 3:25 · Show a limitation and close

> Before I finish, I’ll try asking for a conversion using different wording.

**Action.** Return to the app. With **BM25** selected, search `My text value needs to become an integer`. Point to the first result, **How do I convert a number to a string?**

> I asked for a string to become a number, but the top result goes in the opposite direction. It shares the words “text” and “value.” The intended FAQ uses different wording, so the search misses it. Both methods depend on word overlap.

**Action (optional).** Search `zzyzxqq`. Hold on the no-match message and read the next line. If you skip this search, skip that line too.

> When a query has no words in the index, the app shows a no-match message.

**Action.** Return to the GitHub README for the closing line.

> The repository has the setup instructions, source code, and evaluation so you can run the same demo yourself. Thanks for watching.

## After recording

1. Watch the exported video and confirm the search results, method switch, evaluation output, and narration are clear.
2. Upload the file in Illinois Media Space using **Add New → Media Upload**. A title such as **CS 410 Project Tutorial — FAQ Search Engine** works. Add a short description, wait for processing, and verify that course staff can play the shared video. [Illinois Media Space upload instructions](https://answers.uillinois.edu/illinois/59252)
3. Copy the actual video URL and use the paste-ready block in [FINAL_SUBMISSION.md](FINAL_SUBMISSION.md). Append the GitHub and video links to the existing TextData proposal. Once both links are saved, add `#report` alongside the existing tags, then reopen the entry and test both links.
