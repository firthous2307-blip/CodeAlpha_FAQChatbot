#  CodeAlpha FAQ Chatbot

## Overview

The FAQ Chatbot is an Artificial Intelligence project developed as part of the CodeAlpha AI Internship Program.

This chatbot uses Natural Language Processing (NLP) techniques to answer user questions based on a predefined Frequently Asked Questions (FAQ) dataset. The system compares the user's question with stored questions and returns the most relevant answer using TF-IDF Vectorization and Cosine Similarity.

## Features

* Interactive chatbot interface built with Streamlit
* Answers questions from a predefined FAQ database
* Uses Natural Language Processing (NLP)
* TF-IDF Vectorization for text processing
* Cosine Similarity for finding the best matching question
* Handles unknown questions gracefully
* Fast and user-friendly interface

## Technologies Used

* Python
* Streamlit
* Pandas
* Scikit-learn
* NLP (Natural Language Processing)

## Project Structure

CodeAlpha_FAQChatbot/

├── app.py

├── faq_data.csv

├── requirements.txt

└── README.md

## Installation

### Step 1: Clone the Repository

git clone https://github.com/firthous2307-blip/CodeAlpha_FAQChatbot
### Step 2: Navigate to the Project Directory

cd CodeAlpha_FAQChatbot

### Step 3: Install Dependencies

pip install -r requirements.txt

### Step 4: Run the Application

streamlit run app.py
## Screenshots

### Chatbot Interface
![Chatbot](screenshots/chatbot_home.png)

### Answer Example
![Answer Example](screenshots/answer_demo.png)

### Unknown Question Example
![Unknown Question](screenshots/unknown_question.png)

## How It Works

1. The chatbot loads FAQ data from a CSV file.
2. Questions are converted into numerical vectors using TF-IDF Vectorization.
3. The user's question is transformed into a vector.
4. Cosine Similarity is used to compare the user's question with stored FAQ questions.
5. The most relevant answer is displayed.
6. If no suitable match is found, the chatbot informs the user that it does not know the answer.

## Sample Questions

* What is AI?
* What is Machine Learning?
* What is Python?
* What is NLP?
* What is Deep Learning?

## Sample Unknown Questions

* What is Cricket?
* Who is the Prime Minister of India?
* What is Football?

The chatbot will display an appropriate message when the answer is not available in the FAQ dataset.

## Future Enhancements

* Add more FAQ questions and answers
* Support multiple languages
* Integrate speech-to-text functionality
* Connect with external knowledge bases
* Improve NLP accuracy using advanced models

## Internship Information

Project Name: FAQ Chatbot

Internship: CodeAlpha Artificial Intelligence Internship

## Author

Firthous S

## License

This project is developed for educational and internship purposes.
