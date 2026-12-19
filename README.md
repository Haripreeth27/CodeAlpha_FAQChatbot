# AI FAQ Chatbot

A small web app that answers questions about AI, machine learning and Python by finding the closest match in a set of FAQs. Built during my Artificial Intelligence internship at CodeAlpha.

![The chatbot answering "Tell me about machine learning"](docs/screenshot.png)

## How it works

1. TF-IDF turns your question and the 18 stored FAQ questions into vectors.
2. Cosine similarity scores your question against each FAQ.
3. If the best score is above 0.2, the app shows that answer, the matched FAQ and the score. Otherwise it says it doesn't know.

| You ask | Closest FAQ | Score | Result |
| :-- | :-- | :-: | :-- |
| who made python | Who developed Python? | 0.58 | Answered |
| Tell me about machine learning | What is Machine Learning? | 0.49 | Answered |
| what is the weather today | What is Python? | 0.11 | "I don't know" |

## Run it locally

You need Python 3 installed.

```bash
git clone https://github.com/Haripreeth27/CodeAlpha_FAQChatbot.git
cd CodeAlpha_FAQChatbot
pip install -r requirements.txt
python -m streamlit run app.py
```

The app opens at http://localhost:8501.

## Add your own questions

Edit the `faq` dictionary at the top of `app.py`. Each key is a question and each value is its answer.

## Limitations

TF-IDF matches words, not meaning, so a question phrased with entirely different words from the FAQ may not be matched.

## Built with

Python, Streamlit, scikit-learn
