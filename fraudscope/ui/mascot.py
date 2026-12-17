"""Grace's speech bubble, and a Streamlit row that puts the live 3D Grace beside it.

Grace herself lives in grace3d.py (the real 3D model from github.com/smitkohale/grace).
bubble() has no Streamlit import, so it is unit-testable.
"""

from __future__ import annotations

import html


def bubble(message: str, *, title: str = "Grace", raw_html: bool = False, tail: str = "left") -> str:
    """A speech bubble. message is escaped unless raw_html is set. tail: left or none."""
    body = message if raw_html else html.escape(message)
    cls = "bubble" if tail == "left" else "bubble bubble-plain"
    return (
        f'<div class="{cls}"><div class="bubble-title">{html.escape(title)}</div>'
        f'<div class="bubble-body">{body}</div></div>'
    )


def guide_row(message: str, *, title: str = "Grace", state: str = "idle", height: int = 170,
              figure: float = 0.26, raw_html: bool = True, label: str = "Grace, the guide") -> None:
    """Live Grace on the left, her speech bubble on the right."""
    import streamlit as st

    from .grace3d import grace

    left, right = st.columns([figure, 1 - figure], gap="small", vertical_alignment="center")
    with left:
        grace(state, height=height, label=label)
    with right:
        st.markdown(bubble(message, title=title, raw_html=raw_html), unsafe_allow_html=True)
