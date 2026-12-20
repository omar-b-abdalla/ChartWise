import json

import streamlit as st

from datetime import datetime


def settings():
    st.header("Settings")
    st.caption("Configure RAG settings and integrations")

    st.subheader("Search Options")
    col1, col2 = st.columns(2)
    with col1:
        st.session_state['web_enabled'] = st.toggle("Web search")
    with col2:
        st.session_state['db_enabled'] = st.toggle('Db searching')

    st.subheader("Export Data")
    export_data_settings = st.container(border=True)
    with export_data_settings:
        st.write("Chat History")
        st.download_button(
            label="Download",
            data=json.dumps(st.session_state["chat_history"]),
            file_name=f"local-rag-chat-{datetime.now().strftime('%Y-%m-%d-%H-%M-%S')}.json",
            mime="application/json",
        )

    st.select_slider(
            "Top K",
            options=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            help="The number of most similar documents to retrieve in response to a query.",
            value=st.session_state["top_k"],
            key="top_k",
        )

    with st.expander("Developer"):
        state = dict(sorted(st.session_state.items()))
        st.write(state)