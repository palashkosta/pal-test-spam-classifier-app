import streamlit as st
import joblib
import re

@st.cache_resource
def load_artifacts():
    model = joblib.load("pal_test_spam_model_lr.pkl")
    vectorizer = joblib.load("pal_test_vectorizer_idf.pkl")
    return model, vectorizer

model, vectorizer = load_artifacts()

def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[^a-z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

st.set_page_config(page_title="Spam Classifier", page_icon="📩")
st.title("📩 SMS Spam Classifier")
st.markdown("Detect whether a message is **Spam or Ham (Safe)**")

user_input = st.text_area("Enter your message here:", height=150)

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter a message.")
    else:
        clean = clean_text(user_input)
        vector = vectorizer.transform([clean])
        prediction = model.predict(vector)[0]
        if prediction == 1:
            st.error("🚨 This message is likely **SPAM**!")
        else:
            st.success("✅ This message seems **SAFE (HAM)**.")
