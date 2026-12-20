<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo.svg">
    <img src="docs/images/logo-dark.svg" alt="ChartWise logo" width="50" height="50">
  </picture>
  ChartWise
</h1>

**ChartWise** is an AI-powered business analysis assistant that helps analysts extract insights from multiple data sources through natural language interaction. Built on the powerful combination of Streamlit and large language models, ChartWise connects to various data sources and provides context-aware responses to business questions.

## System Architecture
![ChartWise system architecture](docs/images/architecture.jpg)

## Features

### Multi-source Data Integration
- **Document Analysis**: PDF, DOCX, EPUB, IPYNB, JSON, MD, PPT, PPTX, TXT, CSV
- **Chart Recognition**: Extract insights from charts and visualizations (PNG, JPG, JPEG, SVG) using ChartGemma model
- **Web Content**: Scrape and analyze webpage content
- **Database Connectivity**: Connect to PostgreSQL databases and query using natural language
- **Web Search**: Access real-time information via Tavily search API

### Advanced RAG Pipeline
- **Query Decomposition**: Break complex questions into manageable sub-questions
- **Creative Multi-Query Retrieval**: Generate multiple perspectives for better document retrieval

  ![Query analysis and creative multi-query retrieval](docs/images/query-analysis.jpg)

- **Context Synthesis**: Combine information from multiple sources for comprehensive answers
- **SQL Generation**: Convert natural language to SQL queries

### User-friendly Interface
- **Chat Interface**: Natural conversation with AI assistant
- **Data Source Management**: Easy upload and management of documents
- **Configurable Settings**: Adjust retrieval parameters, toggle features
- **Export Capability**: Save conversation history for later reference


## Overview
![Data sources tab](docs/images/ui-data-sources.jpg)
![Settings tab](docs/images/ui-settings.jpg)


## 📋 Prerequisites

- Python 3.10
- PostgreSQL (optional, for database connectivity)
- OpenAI API key
- Tavily API key (for web search functionality)

## Installation

```bash
# Clone the repository
git clone https://github.com/omar-b-abdalla/ChartWise.git
cd ChartWise

# Create a conda environment
conda env create -f environment.yml

# Activate the environment
conda activate ai-b-chatbot
```

## Configuration

Create a `.env` file in the root directory with the following variables:

```
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Running the Application

```bash
streamlit run main.py
```

Navigate to http://localhost:8501 in your web browser to access ChartWise.

## Core Components

### Data Sources

#### Local Files
Upload and process documents for analysis:

```python
# Supported file formats
supported_files = (
    "csv", "docx", "epub", "ipynb", "json", "md", 
    "pdf", "ppt", "pptx", "txt",
)
```

#### Chart Images
Upload and analyze charts and visualizations. The system extracts data and insights from visual elements using ChartGemma, a powerful vision-language model from Hugging Face specifically designed for chart understanding and interpretation.

#### Websites
Enter URLs to scrape and analyze web content. Uses `WebBaseLoader` from LangChain with BeautifulSoup for parsing.

#### Database
Connect to PostgreSQL databases and query them using natural language:
- Enter connection details (host, port, username, password, database name)
- Ask questions in plain English
- The system generates SQL, runs the query, and presents results in natural language

### RAG Pipeline

The Retrieval Augmented Generation pipeline is the core of ChartWise:

1. **Query Analysis**: Decompose complex questions into sub-components
2. **Document Retrieval**: Find relevant content from uploaded documents
3. **Web Search**: Supplement with real-time information from Tavily search API when needed
4. **Database Queries**: Generate and execute SQL for database-related questions
5. **Response Synthesis**: Combine information from all sources into a coherent answer

### Tech Stack Details

#### Frontend
- **Streamlit**: Web application framework
- **UI Components**: Custom components for chat, sidebar, tabs

#### Backend / AI
- **LangChain**: Framework for LLM application development
- **OpenAI**: GPT-4o-mini for advanced language processing
- **ChartGemma**: Hugging Face model for chart and visualization analysis
- **Chroma**: Vector database for similarity search
- **PyTorch**: Deep learning framework
- **Transformers**: Hugging Face transformers library for model access

#### Data Processing
- **Pandas/NumPy**: Data manipulation
- **PyPDF2**: PDF processing
- **BeautifulSoup**: Web scraping and HTML parsing
- **PostgreSQL**: Database connectivity via psycopg2

#### External APIs
- **OpenAI API**: For language model access
- **Tavily API**: For web search functionality
- **Hugging Face**: For accessing the ChartGemma model

## Project Files Structure

```
ChartWise
│
├── main.py                 # Application entry point
│
├── components/             # UI components
│   ├── chatbox.py          # Chat interface
│   ├── header.py           # Page header
│   ├── page_config.py      # Page configuration
│   ├── page_state.py       # Application state management
│   ├── sidebar.py          # Sidebar interface
│   │
│   └── tabs/               # Sidebar tabs
│       ├── chart_image.py  # Chart image processing
│       ├── database.py     # Database connection
│       ├── local_files.py  # Document upload
│       ├── settings.py     # App settings
│       ├── sources.py      # Data sources management
│       └── website.py      # Website content
│
├── utils/                  # Utilities
│   ├── helpers.py          # Helper functions
│   ├── logs.py             # Logging
│   ├── openai.py           # OpenAI integration
│   ├── web_searching.py    # Tavily web search integration
│   ├── datahbase.py        # Database functionality
│   ├── queryTranslation.py # Query processing
│   │
│   ├── pipelines/          # Processing pipelines
│   │   ├── local_files_pipeline.py  # Document processing
│   │   └── rag_pipline.py           # RAG implementation
│   │
│   └── prompts/            # LLM prompt templates
│       └── database.py     # Database-related prompts
│
└── assets/                 # Static assets
    └── logo.svg            # Application logo
```

## 📝 Usage Examples

### Document Analysis
1. Upload documents via the "Local Files" tab
2. Ask questions about the document content
3. Receive context-aware responses from the AI assistant

### Chart Analysis
1. Upload chart images via the "Chart Images" tab
2. Ask for insights, trends, or specific data points
3. The system uses ChartGemma to analyze the visual elements and provide detailed interpretations

### Database Queries
1. Connect to your PostgreSQL database in the "Database" tab
2. Ask business questions in natural language
3. ChartWise translates to SQL, queries the database, and explains the results

### Web Search Integration
1. Enable web search in Settings
2. Ask questions that require current information
3. ChartWise combines document knowledge with web search results

## 🛠️ Configuration Options

In the Settings tab, you can:
- Toggle web search functionality
- Toggle database integration
- Adjust the "Top K" parameter for document retrieval
- Export chat history
- Access developer settings

## Team

ChartWise was built as a team project at the KAUST AI Summer School (2024), where it placed third among more than 50 projects. The team: Sameer, Abdullah, Omar H. and Omar B.

This repository is a public copy of the team's original repository, shared with the team's agreement.

## 📄 License

This project is licensed under the GNU General Public License v3.0; see the LICENSE file for details.

## 🔗 References

- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangChain Documentation](https://python.langchain.com/docs/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [Tavily API Documentation](https://docs.tavily.com/)
- [Hugging Face ChartGemma Model](https://huggingface.co/google/chart-gemma)
