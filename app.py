import os
import streamlit as st
import streamlit.components.v1 as components

# Konfigurasi halaman
st.set_page_config(
    page_title="AAS AA-7000 — Simulasi 3D Interaktif",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hilangkan header, footer, padding bawaan Streamlit; iframe memenuhi layar
st.markdown("""
<style>
    header[data-testid="stHeader"], footer, #MainMenu {
        display: none !important;
        visibility: hidden !important;
    }
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
        z-index: 99999 !important;
    }
    html, body {
        overflow: hidden !important;
        background-color: #0e1030 !important;
        margin: 0 !important;
        padding: 0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Baca file index.html yang berada di folder yang sama dengan app.py
HTML_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")


@st.cache_data
def load_html(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


try:
    html_code = load_html(HTML_PATH)
    # Render HTML langsung (tanpa perlu hosting GitHub Pages)
    components.html(html_code, height=1000, scrolling=False)
except FileNotFoundError:
    st.error("File index.html tidak ditemukan. Letakkan index.html di folder yang sama dengan app.py.")
