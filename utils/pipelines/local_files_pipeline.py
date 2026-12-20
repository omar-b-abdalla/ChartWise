from utils.helpers import pdf_read, get_chunks, chart_loader
from utils.helpers import create_vector_store
import streamlit as st
from langchain_core.documents import Document

def pipeline(uploaded_files):
    docs = pdf_read(uploaded_files)
    
    split_docs = get_chunks(docs)
    
    return split_docs

def local_files_pipeline(uploaded_files):
    split_docs = pipeline(uploaded_files)
    st.session_state.local_files_docs = split_docs

def website_pipeline(web_docs):
    st.session_state.web_docs = web_docs

def charts_pipeline(charts_responses):
    split_docs = get_chunks(charts_responses)
    st.session_state.charts_docs = split_docs