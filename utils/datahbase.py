import psycopg2
from langchain_openai import ChatOpenAI
from utils.prompts.database import get_query_prompt, get_response_prompt
from langchain_core.output_parsers import StrOutputParser
import utils.logs as logs
from langchain_community.utilities import SQLDatabase
from langchain_core.documents import Document
import streamlit as st
import re
from utils.helpers import get_chunks

llm = ChatOpenAI(
    temperature=0,
    model_name="gpt-4o-mini"
)
pattern = r'```sql\n(.*?)\n```'

def connect_database(username, port, host, password, database):
    postgres_uri = f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
    st.session_state.db = SQLDatabase.from_uri(postgres_uri)


def run_query(query):
    return st.session_state.db.run(query) if st.session_state.db else "Please connect to database"


def get_database_schema():
    return st.session_state.db.get_table_info() if st.session_state.db else "Please connect to database"

def get_query_from_LLM(question):
    chain = get_query_prompt | llm | StrOutputParser()

    response = chain.invoke({
        "question": question,
        "schema": get_database_schema()
    })
    response = re.search(pattern, response, re.DOTALL)
    print(response)
    return response.group(1)


def get_response_for_query_result(question, query, result):

    chain = get_response_prompt | llm | StrOutputParser()

    response = chain.invoke({
        "question": question,
        "schema": get_database_schema(),
        "query": query,
        "result": result
    })

    return response


def database_search(user_query):
    sql_query = get_query_from_LLM(user_query)
    logs.log.info(f'sql_query: {sql_query}')
    result = run_query(sql_query)
    logs.log.info(f'sql query result: {result}')
    response = get_response_for_query_result(user_query, sql_query, result)
    logs.log.info(f'database final response: {response}')
    database_doc = Document(page_content=response)
    split_docs = get_chunks([database_doc])
    st.session_state.database_docs = split_docs
    return database_doc


    