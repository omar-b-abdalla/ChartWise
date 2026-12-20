import streamlit as st
from langchain_community.document_loaders import WebBaseLoader
import bs4
from urllib.parse import urlparse

from utils.pipelines.local_files_pipeline import website_pipeline

def ensure_https(url):
    parsed = urlparse(url)
    if parsed.scheme.lower() != "https":
        return f"https://{parsed.netloc}{parsed.path}"
    return url

def website():
    if "websites" not in st.session_state:
        st.session_state["websites"] = []

    st.write("Enter a Website")
    col1, col2 = st.columns([1, 0.2])
    with col1:
        new_website = st.text_input("Enter a Website", label_visibility="collapsed")
    with col2:
        add_button = st.button("➕")

    # If the add button is clicked, append the new website to our list
    if add_button and new_website != "":
        st.session_state["websites"].append(ensure_https(new_website))
        st.session_state["websites"] = sorted(set(st.session_state["websites"]))

    if st.session_state["websites"]:
        st.markdown("<p>Website(s)</p>", unsafe_allow_html=True)
        for site in st.session_state["websites"]:
            st.caption(f"- {site}")
        st.write("")

        process_button = st.button("Process", key="process_website")

        if process_button:
            loader = WebBaseLoader(
                web_paths=st.session_state["websites"],
                bs_kwargs=dict(parse_only=bs4.SoupStrainer(class_=("post-content", "post-title", "post-header")))
            )
            documents = loader.load()
            website_pipeline(documents)
            st.write(f"Loaded {len(documents)} documents.")

