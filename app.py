import streamlit as st
import pickle
import string
import nltk
from nltk.corpus import stopwords

# --- PREPROCESSING SETUP ---
nltk.download("stopwords")
stop_words = set(stopwords.words("english"))

def clean_text(txt):
    # 1. Lowercase
    txt = txt.lower()
    # 2. Remove Punctuation
    txt = txt.translate(str.maketrans("", "", string.punctuation))
    # 3. Remove Numbers
    txt = "".join([i for i in txt if not i.isdigit()])
    # 4. Remove Emojis & Stopwords
    words = txt.split()
    cleaned = [w for w in words if w.isascii() and w not in stop_words]
    return " ".join(cleaned)

# --- LOAD SAVED MODELS ---
# Make sure these filenames match exactly what you saved in Jupyter
with open('tfidf_vectorizer.pkl', 'rb') as f:
    tfidf = pickle.load(f)

with open('emotion_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Your specific mapping from the notebook
emotions_dict = {0: 'Sadness', 1: 'Anger', 2: 'Love', 3: 'Surprise', 4: 'Fear', 5: 'Joy'}

# --- STREAMLIT UI ---
st.set_page_config(page_title="Emotion Detector", page_icon="🎭")

st.title("🎭 NLP Emotion Detector")
st.markdown("Enter a sentence below to see the predicted emotion.")

user_input = st.text_area("How are you feeling?", placeholder="Type here...")

if st.button("Analyze Emotion"):
    if user_input.strip():
        # 1. Clean the input using your notebook logic
        cleaned_input = clean_text(user_input)
        
        # 2. Transform using the saved TF-IDF
        vector_input = tfidf.transform([cleaned_input])
        
        # 3. Predict using the saved Logistic model
        prediction = model.predict(vector_input)[0]
        result = emotions_dict[prediction]
        
        # 4. Display result
        st.success(f"The detected emotion is: **{result}**")
    else:
        st.warning("Please enter some text to analyze.")