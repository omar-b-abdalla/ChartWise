import streamlit as st

from utils.helpers import pdf_read, get_chunks, get_vectorstore
from utils.openai import get_conversation_chain
from utils.pipelines.local_files_pipeline import local_files_pipeline
import utils.logs as logs

supported_files = (
    "csv",
    "docx",
    "epub",
    "ipynb",
    "json",
    "md",
    "pdf",
    "ppt",
    "pptx",
    "txt",
)


def local_files():
    uploaded_files = st.file_uploader('Upload your files here', accept_multiple_files=True, type=supported_files)

    if len(uploaded_files) > 0:
        st.session_state['file_list'] = uploaded_files

        with st.spinner('Processing...'):
            logs.log.info('local_files')
            local_files_pipeline(uploaded_files)
