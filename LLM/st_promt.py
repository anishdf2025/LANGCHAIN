from langchain_openai import OpenAI
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model='gpt-3.5-turbo-instruct')

st.header('Research Tool')

# FIXED: correct input widget
user_prompt = st.text_input('Enter the prompt')

if st.button('Summarization'):
    result = llm.invoke(user_prompt)
    st.write(result)
