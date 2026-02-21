import streamlit as st
from google import genai

API_KEY = st.secrets["GOOGLE"]["api_key"]

client = genai.Client(api_key = API_KEY)
st.header("English to Spanish Translator")
t = st.text_input("Input: ")
if st.button("Generate"):
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents= ["translate this english sentence into spanish ",t]
    )
    st.write(response.text)

