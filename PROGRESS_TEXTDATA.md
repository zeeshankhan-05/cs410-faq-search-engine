> Historical Week 13 progress report from the supplied prototype. Already submitted according to the project handoff. Do not append it again or replace it with the final results. Its “remaining tasks” describe that earlier stage.

# Progress Report (paste into your existing TextData proposal)

Add `#progress` next to the `#project #proposal` hashtags at the top of your existing post, then append this section below the original project description:

## Progress Report

**Progress made:** Since submitting the proposal, I started building the FAQ/Q&A search engine. I put together a small dataset of 70 questions and answers based on the public Python FAQs. I built a basic text search system that preprocesses the entries, creates an inverted index, and ranks results using TF-IDF and BM25. I also made a simple local web interface where users can type a question and see the top results. I created 20 test questions to compare the two methods. So far, TF-IDF got an MRR of 0.725 and BM25 got 0.783. Both got Precision@5 of 0.180, and 13 automated tests passed.

**Remaining tasks:** I still need to review the data and test questions, improve any weak search results, and finish testing the interface. I also need to put the project in a public GitHub repository, finish the documentation, record the demo presentation, and add the final links to TextData.

**Challenges:** The biggest challenge is finding relevant answers when the user's question uses different words from the original FAQ. The dataset and test set are also small, so the evaluation is only a starting point. I want to keep the project simple and make sure the main search features work reliably before the final submission.
