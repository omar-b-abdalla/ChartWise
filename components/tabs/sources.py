import streamlit as st
from components.tabs.website import website
from components.tabs.chart_image import chart_image 
from components.tabs.local_files import local_files
from components.tabs.database import database

def sources():
    st.title("Directly import your data")
    st.caption("Convert your data into embeddings for utilization during chat")
    st.write("")

    with st.expander("📈 &nbsp; **Chart Images**", expanded=False):
        chart_image()
        
    with st.expander("💻 &nbsp; **Local Files**", expanded=True):
        local_files()

    with st.expander("🌐 &nbsp; **Website**", expanded=False):
        website()

    with st.expander("🗄️ &nbsp; **Database**", expanded=False):
        database()

    
