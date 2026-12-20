from typing import List
from langchain.retrievers import MultiQueryRetriever
from langchain.chains import LLMChain
from pydantic import BaseModel, Field
import logging
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate

# Output parser
class LineList(BaseModel):
    lines: List[str] = Field(description="Lines of text")

class LineListOutputParser(PydanticOutputParser):
    def __init__(self) -> None:
        super().__init__(pydantic_object=LineList)

    def parse(self, text: str) -> LineList:
        lines = text.strip().split("\n")
        return LineList(lines=lines)

def setup_retriever(docs):
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma.from_documents(docs, embeddings)
    return vectorstore

def generate_creative_retriever(question: str, docs, k: int = 5):
    # Setup vector store
    vectorstore = setup_retriever(docs)
    
    # Retrieve top k similar documents
    initial_docs = vectorstore.similarity_search(question, k=k)
    context = "\n".join([doc.page_content for doc in initial_docs])

    # Define output parser
    output_parser = LineListOutputParser()

    sub_template = f"""
    You are an AI language model assistant. Your task is to generate three different versions of the given user question to retrieve relevant documents from a vector database. Use the provided context to inform your question generation. By generating multiple perspectives on the user question, your goal is to help the user overcome some of the limitations of the distance-based similarity search. Provide these alternative questions separated by newlines.

    Context: {context}
    """


    # Define prompt template
    QUERY_PROMPT = PromptTemplate(
        input_variables=["question"],
        template= sub_template + f'\nOriginal question: {question}\nGenerated questions: '
    )

    # Setup LLM
    llm = ChatOpenAI(temperature=0)

    # Create LLMChain
    llm_chain = LLMChain(llm=llm, prompt=QUERY_PROMPT, output_parser=output_parser)

    retriever = MultiQueryRetriever(
    retriever=vectorstore.as_retriever(), llm_chain=llm_chain, parser_key="lines"
    )  
    logging.basicConfig()
    logging.getLogger("langchain.retrievers.multi_query").setLevel(logging.INFO)
    return retriever