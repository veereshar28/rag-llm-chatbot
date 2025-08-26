import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain
import os

# Read API key from environment variable
OPENAI_API_KEY =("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")

st.set_page_config(page_title="Chatbot", page_icon="🤖")
st.title("🤖 OpenAI Chatbot")

if not OPENAI_API_KEY:
    st.error("OPENAI_API_KEY is not set. Please set it in your environment variables.")
else:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, openai_api_key=OPENAI_API_KEY)

    template = "You are a helpful assistant. Answer the question clearly. Question: {question}"
    prompt = PromptTemplate(template=template, input_variables=["question"])

    chain = LLMChain(llm=llm, prompt=prompt)

    user_input = st.text_input("Ask me anything:")

    if st.button("Send") and user_input:
        with st.spinner("Thinking..."):
            response = chain.run(question=user_input)
        st.success(response)

