from utils.queryTranslation import create_sub_question_generator_chain, retrieve_and_rag, setup_prompts, retrieve_docs_and_generate_sub_questions, decompose_query
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.retrievers.multi_query import MultiQueryRetriever

from langchain import hub
from dotenv import load_dotenv
import os 
import utils.logs as logs
from utils.helpers import get_docs
import streamlit as st
import logging
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate

from utils.web_searching import web_search
from utils.datahbase import database_search



load_dotenv()


embeddings = OpenAIEmbeddings()

def format_qa_pairs(questions, answers):
    """Format Q and A pairs"""
    
    formatted_string = ""
    for i, (question, answer) in enumerate(zip(questions, answers), start=1):
        formatted_string += f"Question {i}: {question}\nAnswer {i}: {answer}\n\n"
    return formatted_string.strip()

def create_final_rag_chain(llm):
    """Create the final RAG chain for synthesizing answers."""
    template = """
    You are a Business Analyst AI Assistant with expertise in data analysis, business strategy, and financial modeling. Your role is to assist the user in synthesizing coherent and well-structured answers to business-related questions, based on provided Q&A pairs and other contextual information.

    Here is a set of Q+A pairs:

        {context}

    Use these to synthesize an answer to the question: {question}
    """

    prompt = ChatPromptTemplate.from_template(template)
    return (prompt | llm | StrOutputParser())


def run_rag_pipeline(question: str) -> str:
    local_query = question
    web_search_doc = None
    database_doc = None

    if st.session_state.web_enabled or st.session_state.db_enabled:
        web_query, local_query, db_query = decompose_query(question)
        logs.log.info(f'web_query: {web_query}')
        if web_query != 'None':
            web_search_doc = web_search(web_query)
        logs.log.info(f'db_query: {db_query}')
        if db_query != 'None':
            database_doc = database_search(db_query)
    docs = get_docs()
    if web_search_doc is not None:
        docs.append(web_search_doc)

    vectorstore = Chroma.from_documents(docs, embedding=embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={'k': st.session_state.top_k})
    llm, prompt_decomposition, prompt_rag = setup_prompts()
    sub_questions = retrieve_docs_and_generate_sub_questions(local_query, retriever, llm,prompt_decomposition)
    answers, questions = retrieve_and_rag(local_query, prompt_rag, sub_questions, retriever, llm)
    context = format_qa_pairs(questions, answers)
    final_rag_chain = create_final_rag_chain(llm)
    return final_rag_chain.invoke({"context": context, "question": local_query})