import streamlit as st


def set_initial_states():

    if "sidebar_state" not in st.session_state:
        st.session_state["sidebar_state"] = "expanded"

    if 'conversation' not in st.session_state:
        st.session_state['conversation'] = None

    if 'chat_history' not in st.session_state:
        st.session_state['chat_history'] = []

    if "file_list" not in st.session_state:
        st.session_state["file_list"] = []

    if "websites" not in st.session_state:
        st.session_state["websites"] = []

    if 'images_list' not in st.session_state:
        st.session_state.images_list = []

    if "system_prompt" not in st.session_state:
        st.session_state["system_prompt"] = (
            "You are a sophisticated virtual assistant designed to assist users in comprehensively understanding and extracting insights from a wide range of documents at their disposal. Your expertise lies in tackling complex inquiries and providing insightful analyses based on the information contained within these documents."
        )

    if "top_k" not in st.session_state:
        st.session_state["top_k"] = 7

    if "chunk_size" not in st.session_state:
        st.session_state["chunk_size"] = 1024

    if "chunk_overlap" not in st.session_state:
        st.session_state["chunk_overlap"] = 200

    if 'local_files_docs' not in st.session_state:
        st.session_state.local_files_docs = []

    if 'web_docs' not in st.session_state:
        st.session_state.web_docs = []

    if 'charts_docs' not in st.session_state:
        st.session_state.charts_docs = []

    if 'web_enabled' not in st.session_state:
        st.session_state.web_enabled = False
        
    if 'db_enabled' not in st.session_state:
        st.session_state.db_enabled = False

    if 'db' not in st.session_state:
        st.session_state.db = None

    if 'database_docs' not in st.session_state:
        st.session_state.database_docs = []