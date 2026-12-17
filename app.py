"""Streamlit entry point for the Review Authenticity Engine."""

import streamlit as st

from fraudscope.config import MODEL_URL, NOTEBOOK_URL, REPO_URL
from fraudscope.ui import method_tab, rings_tab, score_tab
from fraudscope.ui.grace3d import grace
from fraudscope.ui.style import CSS

st.set_page_config(page_title="Review Authenticity Engine", layout="wide", initial_sidebar_state="collapsed")
st.markdown(CSS, unsafe_allow_html=True)

with st.container(key="hero"):
    text, figure = st.columns([1, 0.34], vertical_alignment="center")
    with text:
        st.markdown(
            f"""<div class="hero-kicker">Fake review detection · research demo</div>
<h1 class="hero-title">Can you trust <em>this review</em>?</h1>
<p class="hero-lede">The Review Authenticity Engine checks product reviews two ways. A language model reads one review
and estimates whether it was machine-made, and a network analysis looks for groups of accounts that post together.
Grace, your guide, explains each step. Click her if you like.</p>
<div class="hero-links">
<a href="{REPO_URL}" target="_blank">Source code</a>
<a href="{MODEL_URL}" target="_blank">Model on Hugging Face</a>
<a href="{NOTEBOOK_URL}" target="_blank">Training notebook</a>
</div>
<div class="hero-stats">
<div><b>DistilBERT</b><span>reads single reviews</span></div>
<div><b>132 groups</b><span>of linked accounts</span></div>
<div><b>3 datasets</b><span>tested beyond our own</span></div>
</div>""",
            unsafe_allow_html=True,
        )
    with figure:
        grace("hello", height=260, label="Grace waving hello")

score, rings, method = st.tabs(["1 · Score a review", "2 · Groups of accounts", "3 · Method and results"])
with score:
    score_tab.render()
with rings:
    rings_tab.render()
with method:
    method_tab.render()

st.markdown(
    f"""<div class="footer"><span>Review Authenticity Engine · research demo, not for moderating real reviews.</span>
<span>Grace is the mascot from <a href="https://github.com/smitkohale/grace" target="_blank">grace</a>.
<a href="{REPO_URL}" target="_blank">Code on GitHub</a></span></div>""",
    unsafe_allow_html=True,
)
