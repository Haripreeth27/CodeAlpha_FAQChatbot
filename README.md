# 🤖 AI FAQ Chatbot

An AI-based FAQ Chatbot developed as part of my Artificial Intelligence Internship at CodeAlpha.

The chatbot uses Natural Language Processing (NLP) techniques to find the most relevant answer for a user's question.

## 🚀 Features

- Interactive web interface using Streamlit
- FAQ-based question answering
- TF-IDF text vectorization
- Cosine Similarity for question matching
- Displays the best matching FAQ
- Shows similarity score
- Handles unknown and empty questions

## 🧠 How It Works

1. The user enters a question.
2. TF-IDF converts the user question and stored FAQ questions into numerical vectors.
3. Cosine Similarity compares the user question with all stored FAQs.
4. The FAQ with the highest similarity score is selected.
5. If the similarity score passes the threshold, the corresponding answer is displayed.

## 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/Haripreeth27/CodeAlpha_FAQChatbot.git