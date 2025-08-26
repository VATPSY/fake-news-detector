import streamlit as st
from src.predict import predict_news

st.title("📰 Fake News Detector (AI Powered)")
st.write("Paste a news article below and click **Check** to classify it as FAKE or REAL.")

user_input = st.text_area("News article text", height=200)

if st.button("Check"):
    if user_input.strip():
        result = predict_news(user_input)
        st.success(f"Prediction: {result}")
    else:
        st.warning("Please paste some text first.")
