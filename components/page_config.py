import streamlit as st
import os

logo_path = os.path.join('assets', 'logo.svg')

def set_page_config():
    st.set_page_config(
        page_title="ChartWise",
        page_icon=logo_path,
        layout="wide",
        initial_sidebar_state=st.session_state["sidebar_state"],
    )
