from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Juegos de Posada",
    page_icon="🪅",
    layout="wide",
)

# Hide Streamlit's default chrome and padding so the game fills the page.
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .stApp {background: #1b1a4b;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      [data-testid="stAppViewContainer"] > .main {padding: 0 !important;}
      [data-testid="stHeader"] {display: none;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).parent.joinpath("index.html").read_text(encoding="utf-8")

# The app is one screen tall and scrolls inside itself; this height fits an iPad.
components.html(html, height=860, scrolling=False)
