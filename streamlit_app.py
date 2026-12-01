"""Streamlit wrapper that loads the fraction calculator (index.html) from the GitHub repo."""
import urllib.request

import streamlit as st
import streamlit.components.v1 as components

RAW_URL = "https://raw.githubusercontent.com/armada86/fractions/main/index.html"

st.set_page_config(page_title="Fraction Calculator", layout="centered")


@st.cache_data(ttl=300)  # re-check the repo every 5 minutes
def load_calculator() -> str:
    try:
        with urllib.request.urlopen(RAW_URL, timeout=10) as r:
            return r.read().decode("utf-8")
    except Exception:
        with open("index.html", encoding="utf-8") as f:  # fallback: local copy
            return f.read()


components.html(load_calculator(), height=820, scrolling=False)
