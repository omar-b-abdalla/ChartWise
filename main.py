import streamlit as st

from components.chatbox import chat_box
from components.header import set_page_header
from components.sidebar import sidebar

from components.page_config import set_page_config
from components.page_state import set_initial_states

from dotenv import load_dotenv

load_dotenv()

set_initial_states()

set_page_config()
set_page_header()


sidebar()
chat_box()