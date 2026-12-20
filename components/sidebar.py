import streamlit as st
import os

from components.tabs.sources import sources
from components.tabs.settings import settings


def sidebar():
    with st.sidebar:
        logo_path = os.path.join('assets', 'logo.svg')
        
        c1, imgslot, c3 = st.columns([0.75,2,0.75])
        
        imgslot.image(logo_path, use_container_width=True)
        
        imgslot.subheader("ChartWise")

        tab1, tab2 = st.sidebar.tabs(["Data Sources", "Settings"])

        with tab1:
            sources()

        with tab2:
            settings()