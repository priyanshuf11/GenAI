import streamlit as st
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

API_KEY = st.secrets["GOOGLE"]["api_key"]
os.environ["GOOGLE_API_KEY"] = API_KEY


st.title("Langchain Demo with Gemini")
input_text = st.text_input("Your question: ")

# 2. Define the Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond concisely."),
    ("user", "Question: {question}")
])

# 3. Initialize Gemini instead of Ollama
# You can use "gemini-1.5-flash" for speed or "gemini-1.5-pro" for complex tasks
model = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=API_KEY)

output_parser = StrOutputParser()

# 4. The Chain remains the same! (The beauty of LangChain)
chain = prompt | model | output_parser

if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)