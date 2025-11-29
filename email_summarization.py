import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])

st.title("Email Summarizer")

email_body = st.text_area("Paste Email Body")

if st.button("Summarize Email"):
    model = genai.GenerativeModel("gemini-2.5-flash")
    prompt = f"Summarize this email into 3-5 bullet points: {email_body}"
    response = model.generate_content(prompt)
    st.write(response.text)