"""Streamlit wrapper that loads the fraction calculator (index.html) from the GitHub repo."""
import urllib.request

import streamlit as st
import streamlit.components.v1 as components

RAW_URL = "https://raw.githubusercontent.com/armada86/fractions/main/index.html"

st.set_page_config(page_title="Fraction Calculator", page_icon="icons/icon-192.png", layout="centered")

# Full-screen look: no Streamlit header/padding, teal background, calculator fills the viewport.
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer, #MainMenu { display: none !important; }
      .stApp { background: linear-gradient(160deg, #2fb4ae 0%, #1b8a93 50%, #0e5f6e 100%) fixed; }
      .block-container { padding: 0 !important; max-width: 480px !important; }
      [data-testid="stVerticalBlock"] { gap: 0 !important; }
      [data-testid="stAppViewContainer"], section.main { overflow: hidden !important; }
      iframe { height: calc(100dvh - 56px) !important; display: block; border: 0; } /* leave room for the Manage app button */
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(ttl=300)  # re-check the repo every 5 minutes
def load_calculator() -> str:
    try:
        with urllib.request.urlopen(RAW_URL, timeout=10) as r:
            return r.read().decode("utf-8")
    except Exception:
        with open("index.html", encoding="utf-8") as f:  # fallback: local copy
            return f.read()


components.html(load_calculator(), height=800, scrolling=False)
