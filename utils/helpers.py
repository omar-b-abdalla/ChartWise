import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from gradio_client import Client, handle_file
import streamlit as st
import os
from PIL import Image
from dotenv import load_dotenv
import io
from langchain_core.documents import Document

load_dotenv()

embeddings = OpenAIEmbeddings()

def pdf_read(pdf_docs):
    text_list = []
    text = ""

    for pdf in pdf_docs:
        try:
            pdf_reader = PdfReader(pdf)
            
            for page in pdf_reader.pages:
                text += page.extract_text() or ""
            
            text_list.append(Document(page_content=text, metadata={'source': pdf.name}))
        
        except Exception as e:
            st.error(f"Error reading {pdf.name}: {e}")
    
    
    return text_list


def chart_loader(charts, input_text):
  client = Client("ahmed-masry/ChartGemma")
  chart_responses = []
  for chart in charts:
    result = client.predict(
        image=handle_file(chart),
        input_text=input_text,
        api_name="/predict",

    )
    chart_responses.append(Document(page_content=result))
  return chart_responses

def get_chunks(text):
    chunk_size = st.session_state.get('chunk_size', 1000)
    chunk_overlap = st.session_state.get('chunk_overlap', 200)
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    chunks = text_splitter.split_documents(text)
    return chunks

def get_vectorstore(text_chunks):
    vectorstore = Chroma.from_documents(documents=text_chunks, embedding=embeddings)
    return vectorstore

def create_vector_store(documents, store_name):
    vector_store = Chroma.from_documents(documents, embeddings, collection_name=store_name)

    st.session_state.vector_stores[store_name] = vector_store

def get_docs():
    return st.session_state.local_files_docs + st.session_state.web_docs + st.session_state.charts_docs + st.session_state.database_docs