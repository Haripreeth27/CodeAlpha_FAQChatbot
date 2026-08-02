import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faq = {
    "What is Artificial Intelligence?":
        "Artificial Intelligence (AI) is the ability of machines to perform tasks that normally require human intelligence.",

    "What is Machine Learning?":
        "Machine Learning is a branch of AI that allows computers to learn patterns from data.",

    "What is Deep Learning?":
        "Deep Learning is a branch of Machine Learning that uses neural networks with multiple layers.",

    "What is NLP?":
        "NLP stands for Natural Language Processing. It helps computers understand and process human language.",

    "What is Python?":
        "Python is a popular high-level programming language used in AI, machine learning, web development and many other fields.",

    "Who developed Python?":
        "Python was created by Guido van Rossum.",

    "What is a chatbot?":
        "A chatbot is a software application designed to interact with users through text or voice.",

    "What is supervised learning?":
        "Supervised learning is a machine learning technique where a model learns from labelled training data.",

    "What is unsupervised learning?":
        "Unsupervised learning is a machine learning technique that finds patterns in data without labelled outputs.",

    "What is a neural network?":
        "A neural network is a machine learning model inspired by the structure and functioning of the human brain.",

    "What is a dataset?":
        "A dataset is a collection of data used for analysis or for training and testing machine learning models.",

    "What is training data?":
        "Training data is the data used to teach a machine learning model.",

    "What is computer vision?":
        "Computer Vision is a field of AI that enables computers to understand and analyse images and videos.",

    "What is data science?":
        "Data Science involves collecting, analysing and interpreting data to extract useful information.",

    "What is an algorithm?":
        "An algorithm is a step-by-step set of instructions used to solve a problem.",

    "What is Streamlit?":
        "Streamlit is a Python framework used to quickly build interactive web applications for data science and machine learning.",

    "What is TF-IDF?":
        "TF-IDF is a technique used to measure the importance of words in documents.",

    "What is cosine similarity?":
        "Cosine similarity measures how similar two text vectors are based on the angle between them."
}

st.title("🤖 AI FAQ Chatbot")

st.write("### Welcome! 👋")
st.write("Ask me anything about Artificial Intelligence, Machine Learning, Python and related technologies.")

st.divider()

question = st.text_input(
    "💬 Ask your question:",
    placeholder="Example: What is Machine Learning?"
)

if st.button("Get Answer 🚀"):

    if question.strip() == "":
        st.warning("⚠️ Please enter a question.")

    else:
        faq_questions = list(faq.keys())

        vectorizer = TfidfVectorizer()

        vectors = vectorizer.fit_transform(faq_questions + [question])

        similarity = cosine_similarity(
            vectors[-1],
            vectors[:-1]
        )

        best_match = similarity.argmax()

        score = similarity[0][best_match]

        if score > 0.2:
            st.success(faq[faq_questions[best_match]])

            st.write("🔍 Matched FAQ:")
            st.info(faq_questions[best_match])

            st.write(f"📊 Similarity Score: {score:.2f}")

        else:
            st.error("Sorry, I don't know the answer.")