import streamlit as st

from utils.helpers import pdf_read, get_chunks, get_vectorstore
from utils.openai import get_conversation_chain
from utils.pipelines.local_files_pipeline import local_files_pipeline
import utils.logs as logs
from utils.datahbase import connect_database, get_query_from_LLM
import re


def database():
    st.title('Connect to database')
    st.text_input(label="Host", key="host", value="localhost")
    st.text_input(label="Port", key="port", value="5433")
    st.text_input(label="Username", key="username", value="postgres")
    st.text_input(label="Password", key="password", value="1234", type="password")
    st.text_input(label="Database", key="database", value="rag_test")
    connectBtn = st.button("Connect")

    if connectBtn:
        connect_database(
            username=st.session_state.username,
            port=st.session_state.port,
            host=st.session_state.host,
            password=st.session_state.password,
            database=st.session_state.database,
        )
        st.success("Database connected")
