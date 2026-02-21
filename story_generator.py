import streamlit as st
from google import genai

API_KEY = st.secrets["GOOGLE"]["api_key"]

client = genai.Client(api_key = API_KEY)
st.header("Short Story Generator")
topic = st.text_input("Input topic: ")
author = st.text_input("Input Author: ")

prompt = f""" 
Write a short story in the style of "{author}" on the topic "{topic}".
 mimic the tone and style of the author, 
 complete the story in 200 words.
"""
if st.button("Generate Story"):
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents= prompt
    )
    st.write(response.text)
