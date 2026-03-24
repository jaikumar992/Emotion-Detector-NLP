# 🎭 Emotion Detector (NLP)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://emotion-detector-nlp-3b3fpmapjvgar2k2wvfyl3.streamlit.app/)

A powerful Natural Language Processing (NLP) application that analyzes text to detect human emotions using Machine Learning.

## 🚀 Live Demo
**Check out the live application here:** 👉 [https://emotion-detector-nlp-3b3fpmapjvgar2k2wvfyl3.streamlit.app/](https://emotion-detector-nlp-3b3fpmapjvgar2k2wvfyl3.streamlit.app/)

---

## 🛠️ Tech Stack & Tools

| Technology | Logo | Usage |
| :--- | :---: | :--- |
| **Python** | ![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54) | Core Programming |
| **Streamlit** | ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white) | UI Framework |
| **Scikit-Learn** | ![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white) | Machine Learning Model |
| **NLTK** | ![NLTK](https://img.shields.io/badge/NLTK-blue?style=for-the-badge) | Natural Language Toolkit |
| **Pandas** | ![Pandas](https://img.shields.io/badge/pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white) | Data Manipulation |

---

## ✨ Key Features
* **Real-time Prediction:** Uses a trained **Logistic Regression** model for high accuracy.
* **Text Pre-processing:** Automated cleaning including lowercase conversion, punctuation removal, and stopword filtering.
* **Multi-Class Classification:** Detects 6 distinct emotions:
  * 😊 **Joy**
  * 😢 **Sadness**
  * 😡 **Anger**
  * ❤️ **Love**
  * 😨 **Fear**
  * 😲 **Surprise**

## 📂 Project Structure
```text
├── app.py              # Streamlit Web Application
├── emotion_model.pkl   # Trained Logistic Regression Model
├── tfidf_vectorizer.pkl # Saved TF-IDF Vectorizer
├── requirements.txt    # Production Dependencies
└── README.md           # Project Documentation
