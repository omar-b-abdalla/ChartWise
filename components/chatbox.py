import streamlit as st
from utils.pipelines.rag_pipline import run_rag_pipeline
from utils.helpers import get_docs
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings


embeddings = OpenAIEmbeddings()

def chat_box():
    if prompt := st.chat_input('How may I help you?'):
        st.session_state['chat_history'].append({"role": "user", "content": prompt})

        docs = get_docs()

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner('Thinking...'):
                if docs or st.session_state.db_enabled:
                    response = run_rag_pipeline(prompt)
                else:
                    response = "I'm sorry, but I don't have any documents to work with. Please upload some documents first."

            st.markdown(response)
            st.session_state['chat_history'].append({"role": "assistant", "content": response})

    # Display chat history
    for message in st.session_state['chat_history'][:-2]:  # Exclude the last two messages as they're already displayed
        with st.chat_message(message["role"]):
            st.markdown(message["content"])