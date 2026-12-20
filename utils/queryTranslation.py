from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from langchain import hub
from dotenv import load_dotenv
import os 
import utils.logs as logs

from typing import List

from langchain.chains import LLMChain
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from pydantic import BaseModel, Field

load_dotenv()


def decompose_query(question):
    template = """
    Decompose the following question into three distinct queries:

    1. **Web search query**: Formulate a query suitable for searching the web, if applicable. Return 'None' if a web search is not needed.
    2. **Local files query**: Formulate a query to search within local files (e.g., PDFs, charts, web documents), if applicable. Return 'None' if searching local files is not needed.
    3. **Database query**: Formulate a query for searching a database, if applicable. This query should address anything related to the database. If the question does not pertain to the database, return 'None'.

    **Example:**
    - Question: "What are the relationships between the sales report and the products sales in the database?"
    - Output:
      - Web search query: None
      - Local files query: What are the sales of products in the report?
      - Database query: What are the sales in the database?

    **Note:** If the question pertains to the database, ensure that the database query is specific and relevant. If the question is ambiguous or does not clearly relate to the database, use a more general query or specify 'None'.

    **Question:** {question}

    **Output format:**
    Web search query: <query or None>
    Local files query: <query or None>
    Database query: <query or None>
    """

    llm = ChatOpenAI(temperature=0.5)

    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | llm | StrOutputParser()
    result = chain.invoke({"question": question})

    print(result)

    web_query, local_query, db_query = result.split("\n")
    web_query = web_query.split(": ")[1].strip()
    local_query = local_query.split(": ")[1].strip()
    db_query = db_query.split(': ')[1].strip()

    return web_query, local_query, db_query

def setup_prompts():
    llm = ChatOpenAI(temperature=0)

    decomposition_template = """
    You are a Business Analyst AI Assistant with expertise in data analysis. Your task is to generate multiple versions of the given user question based on the provided context to retrieve relevant documents from a vector database. The goal is to create variations of the question that address different perspectives, if necessary, to enable more comprehensive document retrieval.

    Follow these steps to structure your output:
    1. **Determine Necessity**: Assess whether the original question requires decomposition into multiple sub-questions. If it does not need to be decomposed, return the original question as is.
    2. **Generate Sub-Questions**: If decomposition is necessary, generate at least 4 distinct sub-questions. Ensure each sub-question:
        - Is related to the original question and the context provided.
        - Addresses different aspects of the business analysis relevant to the context.
        - Provides a unique perspective to help retrieve comprehensive documents.
        - **Focus on Numerical Details**: If the original question involves specific numbers or detailed information, include sub-questions that explicitly address these numerical aspects.
        - **Include General Questions**: Also generate sub-questions that are more general and seek to understand broader relationships or patterns relevant to the context.
    3. **Relevance and Relation**: Make sure each sub-question is relevant to the original question, the provided context, and common business analysis concerns.

    Original question: "{question}"
    Context: "{context}"

    Output (if sub-questions are needed, provide at least 4 sub-questions, including both specific numerical questions and general questions, each separated by a newline; otherwise, return the original question in a single line). Include only the questions:
    """

    prompt_decomposition = ChatPromptTemplate.from_template(decomposition_template)

    rage_template = """
    You are an assistant for question-answering tasks. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say that you don't know. Make sure to include answer from all of the context.

    Question: {question} 

    Context: {context} 

    Answer:"""

    prompt_rag = ChatPromptTemplate.from_template(rage_template)

    return llm, prompt_decomposition, prompt_rag


def create_sub_question_generator_chain(llm, prompt_decomposition):
    return (prompt_decomposition | llm | StrOutputParser() | (lambda x: x.split('\n')))

def retrieve_docs_and_generate_sub_questions(question, retriever, llm, prompt_decomposition):
    relevant_docs = retriever.get_relevant_documents(question)

    context = " ".join([doc.page_content for doc in relevant_docs])
    

    sub_question_generator_chain = create_sub_question_generator_chain(llm, prompt_decomposition)
    sub_questions = sub_question_generator_chain.invoke({"context": context, "question": question})
    
    logs.log.info(f"sub_questions: {sub_questions}")

    return sub_questions

def retrieve_and_rag(question,prompt_rag, sub_questions, retriever, llm):
    """Perform RAG on each sub-question."""
    rag_results = []
    
    for sub_question in sub_questions:
        retrieved_docs = retriever.get_relevant_documents(sub_question)
        answer = (prompt_rag | llm | StrOutputParser()).invoke({
            "context": retrieved_docs, 
            "question": sub_question
        })
        rag_results.append(answer)
    
    return rag_results, sub_questions
