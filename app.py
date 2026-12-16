"""Streamlit entry point for the Review Authenticity Engine."""

import streamlit as st

from fraudscope.config import MODEL_URL, NOTEBOOK_URL, REPO_URL
from fraudscope.ui import method_tab, rings_tab, score_tab
from fraudscope.ui.mascot import grace_svg
from fraudscope.ui.style import CSS

st.set_page_config(page_title="Review Authenticity Engine", layout="wide", initial_sidebar_state="collapsed")
st.markdown(CSS, unsafe_allow_html=True)

st.markdown(
    f"""<div class="hero">
<div>
<div class="hero-kicker">Fake review detection · research demo</div>
<h1>Can you trust <em>this review</em>?</h1>
<p>The Review Authenticity Engine checks product reviews two ways: a language model reads a single review and
estimates whether it was machine-made, and a network analysis looks for groups of accounts that post together.
Grace, your guide, explains each step as you go.</p>
<div class="hero-links">
<a href="{REPO_URL}" target="_blank">Source code</a>
<a href="{MODEL_URL}" target="_blank">Model on Hugging Face</a>
<a href="{NOTEBOOK_URL}" target="_blank">Training notebook</a>
</div>
<div class="hero-steps"><span><b>1</b>Score a single review</span>
<span><b>2</b>Explore groups of accounts</span><span><b>3</b>See what works and what doesn't</span></div>
</div>
<div class="hero-figure">{grace_svg("wave", 170, label="Grace waving hello")}</div>
</div>""",
    unsafe_allow_html=True,
)

score, rings, method = st.tabs(["1 · Score a review", "2 · Groups of accounts", "3 · Method and results"])
with score:
    score_tab.render()
with rings:
    rings_tab.render()
with method:
    method_tab.render()
