from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document
from tavily import TavilyClient
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search.tool import TavilySearchResults
import utils.logs as logs

def get_web_context(query):
    if query.lower() == 'none':
        return None

    search = TavilySearchResults(max_results=5)
    results = search.run(query)

    context = ""
    for r in results:
        title = r.get('title', 'No title')
        content = r.get('content', 'No content')
        url = r.get('url', 'No URL')
        context += f"Title: {title}\nContent: {content}\nURL: {url}\n\n"

    return context.strip()

def generate_web_answer(query, context):
    if not context:
        return "No relevant web search results found."

    template = """Based on the following web search results, answer the question: {query}

    Context:
    {context}

    Answer:"""

    llm = ChatOpenAI(temperature=0)
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"query": query, "context": context})


def web_search(query):
    if not query:
        return None
    web_context = get_web_context(query)
    logs.log.info(f"web_context: {web_context}")
    web_answer = generate_web_answer(query,web_context)
    logs.log.info(f"web_answer: {web_answer}")
    web_doc = Document(page_content=web_answer)
    return web_doc
