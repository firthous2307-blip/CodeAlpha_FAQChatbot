import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page Config
st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Title
st.title("🤖 FAQ Chatbot")
st.write("Ask questions about AI, Python, NLP, and Machine Learning.")

# Load FAQ Data
faq_data = pd.read_csv("faq_data.csv")

questions = faq_data["Question"]

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer(stop_words="english")
question_vectors = vectorizer.fit_transform(questions)

# User Input
user_question = st.text_input("Ask a question:")

# Get Answer Button
if st.button("Get Answer"):
    if user_question:

        user_vector = vectorizer.transform([user_question])

        similarity = cosine_similarity(
            user_vector,
            question_vectors
        )

        best_match = similarity.argmax()

        st.write("Similarity Score:", similarity[0][best_match])

        if similarity[0][best_match] > 0.7:
            answer = faq_data.iloc[best_match]["Answer"]
            st.success(answer)
        else:
             st.error("Sorry, I don't know the answer to that question.")

# Clear Button
if st.button("Clear"):
    st.rerun()
