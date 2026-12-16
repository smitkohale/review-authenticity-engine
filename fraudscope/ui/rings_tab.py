"""Tab 2: browse the reviewer clusters found by the graph analysis."""

from __future__ import annotations

import html

import altair as alt
import networkx as nx
import pandas as pd
import streamlit as st

from .. import rings as rg
from .guide_text import QUESTIONS, answer, story
from .html_parts import legend, stat_tiles
from .mascot import guide
from .palette import ACCENT, BAND_COLORS, GRID, NEUTRAL, TIER_COLORS, band_scale, tier_scale

FILTER_DEFAULTS = {
    "ring_query": "",
    "ring_min_share": 0,
    "ring_sort": next(iter(rg.SORT_OPTIONS)),
    "ring_hide_artifacts": False,
}


@st.cache_data(show_spinner=False)
def _load() -> list[dict]:
    return rg.load_rings()


def _reset_filters() -> None:
    for key, value in FILTER_DEFAULTS.items():
        st.session_state[key] = value


def _on_table_select() -> None:
    rows = st.session_state["ring_table"].selection.rows
    ids = st.session_state.get("ring_visible_ids", [])
    if rows and rows[0] < len(ids):
        st.session_state["selected_cluster"] = ids[rows[0]]


def _on_scatter_select() -> None:
    picked = st.session_state["ring_scatter"].selection.get("pick", [])
    if picked:
        st.session_state["selected_cluster"] = picked[0]["Cluster"]


def _overview_scatter(table: pd.DataFrame, selected) -> alt.Chart:
    pick = alt.selection_point(name="pick", fields=["Cluster"], on="click")
    data = table.assign(Selected=table["Cluster"] == selected)
    return alt.Chart(data).mark_circle().encode(
        x=alt.X("Reviewers:Q", title="Accounts in group", scale=alt.Scale(zero=False, padding=8)),
        y=alt.Y("Planted share:Q", title="Share of planted fakes", axis=alt.Axis(format="%"),
                scale=alt.Scale(domain=[min(0.45, float(table["Planted share"].min()) - 0.05), 1.0])),
        size=alt.Size("Products:Q", scale=alt.Scale(range=[40, 420]), legend=alt.Legend(title="Products", orient="right")),
        color=alt.Color("Risk level:N", scale=band_scale(), legend=alt.Legend(title="Risk level", orient="right")),
        opacity=alt.condition("datum.Selected", alt.value(1.0), alt.value(0.6)),
        stroke=alt.condition("datum.Selected", alt.value("#2a2522"), alt.value("white")),
        strokeWidth=alt.condition("datum.Selected", alt.value(2.5), alt.value(0.8)),
        tooltip=["Cluster", "Reviewers", "Products", alt.Tooltip("Planted share:Q", format=".0%"), "Risk level"],
    ).add_params(pick).properties(height=300).configure_axis(gridColor=GRID).configure_view(strokeWidth=0)


def _label_mix(rings: list[dict]) -> alt.Chart:
    counts = pd.Series([rg.tier_name(r.get("tier")) for ring in rings for r in ring.get("reviews", [])]).value_counts()
    frame = pd.DataFrame({"Label": counts.index, "Reviews": counts.to_numpy()})
    frame["Share"] = frame["Reviews"] / frame["Reviews"].sum()
    order = [k for k in TIER_COLORS if k != "Product"]
    frame["rank"] = frame["Label"].map({k: i for i, k in enumerate(order)})
    return (
        alt.Chart(frame)
        .mark_bar(height=22)
        .encode(
            x=alt.X("sum(Reviews):Q", stack="normalize", axis=alt.Axis(format="%", title=None, tickCount=5)),
            color=alt.Color("Label:N", scale=tier_scale(), legend=None),
            order=alt.Order("rank:Q", sort="ascending"),
            tooltip=["Label", "Reviews", alt.Tooltip("Share:Q", format=".0%")],
        )
        .properties(height=48)
        .configure_view(strokeWidth=0)
    )


def _network_chart(reviews: list[dict]) -> alt.LayerChart:
    g = nx.Graph()
    for r in reviews:
        user, product = f"u:{r.get('user_id')}", f"p:{r.get('asin')}"
        g.add_node(user, kind="Reviewer", label=rg.tier_name(r.get("tier")), name=r.get("user_id"))
        g.add_node(product, kind="Product", label="Product", name=r.get("asin"))
        g.add_edge(user, product, label=rg.tier_name(r.get("tier")))
    pos = nx.spring_layout(g, seed=7, k=0.9 / max(1, len(g) ** 0.5))
    degree = dict(g.degree())

    nodes = pd.DataFrame([{"x": pos[n][0], "y": pos[n][1], "links": degree[n], **g.nodes[n]} for n in g.nodes])
    edges = pd.DataFrame(
        [{"x": pos[a][0], "y": pos[a][1], "x2": pos[b][0], "y2": pos[b][1], "label": d["label"]}
         for a, b, d in g.edges(data=True)]
    )
    axis = alt.Axis(title=None, labels=False, ticks=False, domain=False, grid=False)
    hover = alt.selection_point(name="hover", fields=["label"], on="pointerover", clear="pointerout", empty=True)
    edge_layer = alt.Chart(edges).mark_rule(strokeWidth=1).encode(
        x=alt.X("x:Q", axis=axis), y=alt.Y("y:Q", axis=axis), x2="x2:Q", y2="y2:Q",
        color=alt.Color("label:N", scale=tier_scale(), legend=None),
        opacity=alt.condition(hover, alt.value(0.45), alt.value(0.08)),
    )
    node_layer = alt.Chart(nodes).mark_point(filled=True, stroke="white", strokeWidth=1).encode(
        x="x:Q",
        y="y:Q",
        shape=alt.Shape("kind:N", scale=alt.Scale(domain=["Reviewer", "Product"], range=["circle", "square"]),
                        legend=None),
        size=alt.condition("datum.kind == 'Product'", alt.value(220), alt.value(120)),
        color=alt.Color("label:N", scale=tier_scale(), legend=None),
        opacity=alt.condition(hover, alt.value(1.0), alt.value(0.25)),
        tooltip=[alt.Tooltip("kind:N", title="Type"), alt.Tooltip("name:N", title="ID"),
                 alt.Tooltip("label:N", title="Label"), alt.Tooltip("links:Q", title="Links")],
    ).add_params(hover)
    return (edge_layer + node_layer).properties(height=360).configure_view(strokeWidth=0).interactive()


def _style_labels(frame: pd.DataFrame):
    def color(value: str) -> str:
        c = TIER_COLORS.get(value)
        return f"color: {c}; font-weight: 500" if c else ""

    return frame.style.map(color, subset=["Label"])


def _ring_detail(ring: dict, hide_artifacts: bool) -> None:
    summary = rg.summarize_ring(ring)
    reviews = ring.get("reviews", [])
    shown = [r for r in reviews if not (hide_artifacts and rg.is_low_quality_review(r.get("text", "")))]
    band_color = BAND_COLORS.get(summary["risk"], NEUTRAL)

    st.subheader(f"Group {summary['cluster_id']}", anchor=False)
    st.markdown(guide(_cluster_story(summary, reviews), title="Grace reads this group", pose="point-down",
                      size=96, compact=True, raw_html=True), unsafe_allow_html=True)
    st.markdown(
        stat_tiles([
            {"label": "Planted share", "value": f"{summary['fake_ratio']:.0%}", "note": f"{summary['risk']} risk",
             "color": band_color},
            {"label": "Reviewers", "value": summary["size"], "color": ACCENT},
            {"label": "Products", "value": summary["products"], "color": TIER_COLORS["Product"]},
            {"label": "Garbled text", "value": summary["artifacts"], "note": "word loops, fragments",
             "color": TIER_COLORS["Planted: paraphrased"]},
        ]),
        unsafe_allow_html=True,
    )

    graph_col, table_col = st.columns([1, 1.25], gap="large")
    with graph_col:
        st.markdown(legend({k: v for k, v in TIER_COLORS.items()}), unsafe_allow_html=True)
        st.altair_chart(_network_chart(reviews), use_container_width=True)
        st.markdown(
            '<p class="note">Circles are reviewers, squares are products. Hover a node to isolate its label; '
            "scroll to zoom, drag to pan.</p>",
            unsafe_allow_html=True,
        )
    with table_col:
        st.caption(
            f"{len(shown)} of {len(reviews)} exported reviews"
            + (" (garbled text hidden)" if hide_artifacts and len(shown) < len(reviews) else "")
        )
        table = pd.DataFrame(
            [
                {
                    "Label": rg.tier_name(r.get("tier")),
                    "Text": html.unescape(str(r.get("text", ""))).strip(),
                    "Rating": r.get("rating"),
                    "Reviewer": r.get("user_id"),
                    "Product": r.get("asin"),
                }
                for r in shown
            ]
        )
        if table.empty:
            st.info("Every review in this group is hidden by the garbled-text filter.")
            return
        st.dataframe(
            _style_labels(table),
            hide_index=True,
            use_container_width=True,
            height=430,
            column_config={
                "Label": st.column_config.TextColumn(width="medium"),
                "Text": st.column_config.TextColumn(width="large"),
                "Rating": st.column_config.NumberColumn(format="%.0f", width="small"),
            },
        )


def _cluster_story(summary: dict, reviews: list[dict]) -> str:
    """One plain-language paragraph about the selected group."""
    labels = pd.Series([rg.tier_name(r.get("tier")) for r in reviews])
    planted = labels[labels != "Genuine"]
    kind = planted.value_counts().idxmax().replace("Planted: ", "") if len(planted) else ""
    kind_text = {
        "template": "fill-in-the-blank spam",
        "combinatorial": "mix-and-match templates",
        "paraphrased": "reworded real reviews",
    }.get(kind, kind)
    n_prod = summary["products"]
    parts = [
        f"<p>This group has <b>{summary['size']} accounts</b>. The {summary['reviews']} of their reviews shown "
        f"here are about <b>{n_prod} product{'s' if n_prod != 1 else ''}</b>. "
        f"<span class='hl'>{summary['fake_ratio']:.0%}</span> of the accounts are fakes we planted"
        + (f", mostly {kind_text}." if kind_text else ".")
        + "</p>"
    ]
    if n_prod <= 3 and summary["size"] >= 5:
        parts.append("<p>Many accounts focused on very few products: that's the classic shape of a review ring. "
                     "In the picture, look for circles all wired to the same squares.</p>")
    if summary["artifacts"]:
        parts.append(f"<p>{summary['artifacts']} of the reviews are garbled text from the broken rewording step.</p>")
    return "".join(parts)


def _story_go(delta: int) -> None:
    st.session_state["grace_mode"] = "story"
    st.session_state["ring_story_step"] = st.session_state.get("ring_story_step", 0) + delta


def _story_restart() -> None:
    st.session_state["grace_mode"] = "story"
    st.session_state["ring_story_step"] = 0


def _on_question_pick() -> None:
    if st.session_state.get("ring_question"):
        st.session_state["grace_mode"] = "qa"
        st.session_state["grace_asked"] = st.session_state["ring_question"]


def _on_question_typed() -> None:
    if st.session_state.get("ring_ask", "").strip():
        st.session_state["grace_mode"] = "qa"
        st.session_state["grace_asked"] = st.session_state["ring_ask"]
        st.session_state["ring_question"] = None


def _story_section(stats: dict) -> None:
    chapters = story(stats)
    st.session_state.setdefault("ring_story_step", 0)
    st.session_state.setdefault("grace_mode", "story")
    step = max(0, min(st.session_state["ring_story_step"], len(chapters) - 1))
    st.session_state["ring_story_step"] = step

    left, right = st.columns([1.65, 1], gap="large")
    with left:
        if st.session_state["grace_mode"] == "qa":
            asked = st.session_state.get("grace_asked", "")
            matched, reply = answer(asked)
            title = matched or f"“{asked.strip()[:80]}”"
            st.markdown(guide(reply, title=title, pose="point-right", size=120, raw_html=True),
                        unsafe_allow_html=True)
            st.button("Back to the story", on_click=_story_go, args=(0,), key="story_back_to")
        else:
            title, body = chapters[step]
            dots = "".join(f'<span class="step-dot{" on" if i <= step else ""}"></span>' for i in range(len(chapters)))
            st.markdown(
                guide(f'<div class="steps">{dots}</div>{body}', title=f"{step + 1} of {len(chapters)} · {title}",
                      pose="point-down" if step == len(chapters) - 1 else "point-right", size=120, raw_html=True),
                unsafe_allow_html=True,
            )
            b1, b2, _ = st.columns([1, 1, 2.2])
            b1.button("Back", on_click=_story_go, args=(-1,), disabled=step == 0, use_container_width=True,
                      key="story_back")
            if step < len(chapters) - 1:
                b2.button("Next", type="primary", on_click=_story_go, args=(1,), use_container_width=True,
                          key="story_next")
            else:
                b2.button("Start over", on_click=_story_restart, use_container_width=True, key="story_restart")
    with right:
        st.markdown('<div class="section-kicker">Ask Grace</div>', unsafe_allow_html=True)
        st.pills("Common questions", list(QUESTIONS), key="ring_question", on_change=_on_question_pick,
                 label_visibility="collapsed")
        st.text_input("Or type your own question", key="ring_ask", on_change=_on_question_typed,
                      placeholder="e.g. why are some reviews weird?")
        st.caption("Grace answers from a fixed set of notes about this page.")


def render() -> None:
    rings = _load()
    if not rings:
        st.info("detected_rings.json is missing or empty. Run scripts/build_graph.py to produce it.")
        return

    stats = rg.overview(rings)
    _story_section(stats)
    st.markdown(
        stat_tiles([
            {"label": "Groups found", "value": f"{stats['rings']:,}", "color": ACCENT},
            {"label": "Reviews in groups", "value": f"{stats['reviews']:,}", "color": TIER_COLORS["Product"]},
            {"label": "Median planted share", "value": f"{stats['median_fake_ratio']:.0%}",
             "color": TIER_COLORS["Planted: template"]},
            {"label": "Critical groups", "value": f"{stats['critical']:,}", "note": "80% planted or more",
             "color": BAND_COLORS["Critical"]},
        ]),
        unsafe_allow_html=True,
    )
    st.markdown('<div class="section-kicker">All groups at a glance</div>', unsafe_allow_html=True)
    st.caption("Reviews in groups, by who wrote them")
    st.markdown(legend({k: v for k, v in TIER_COLORS.items() if k != "Product"}), unsafe_allow_html=True)
    st.altair_chart(_label_mix(rings), use_container_width=True)

    for key, value in FILTER_DEFAULTS.items():
        st.session_state.setdefault(key, value)

    f1, f2, f3, f4 = st.columns([2.2, 1.6, 1.8, 0.8], vertical_alignment="bottom")
    f1.text_input("Search", key="ring_query", placeholder="Group, reviewer or product ID")
    f2.slider("Minimum planted share", 0, 100, step=5, format="%d%%", key="ring_min_share")
    f3.selectbox("Sort by", list(rg.SORT_OPTIONS), key="ring_sort")
    f4.button("Reset", on_click=_reset_filters, use_container_width=True)
    hide = st.toggle("Hide garbled text", key="ring_hide_artifacts",
                     help="Repeated words or very low word variety, mostly from the broken paraphrasing step")

    filtered = rg.filter_and_sort(
        rings,
        query=st.session_state["ring_query"],
        min_fake_ratio=st.session_state["ring_min_share"] / 100,
        sort=st.session_state["ring_sort"],
    )
    if not filtered:
        st.info("No groups match these filters.")
        return

    ids = [r.get("cluster_id") for r in filtered]
    st.session_state["ring_visible_ids"] = ids
    if st.session_state.get("selected_cluster") not in ids:
        st.session_state["selected_cluster"] = ids[0]
    selected_id = st.session_state["selected_cluster"]

    table = pd.DataFrame([rg.summarize_ring(r) for r in filtered]).rename(
        columns={
            "cluster_id": "Cluster", "size": "Reviewers", "reviews": "Reviews", "products": "Products",
            "fake_ratio": "Planted share", "risk": "Risk level", "artifacts": "Garbled text",
        }
    )

    chart_col, table_col = st.columns([1.1, 1], gap="large")
    with chart_col:
        st.caption(f"{len(filtered)} of {len(rings)} groups. Click a dot or a row to open it below.")
        st.altair_chart(_overview_scatter(table, selected_id), use_container_width=True,
                        on_select=_on_scatter_select, key="ring_scatter")
    with table_col:
        st.caption("Groups")
        st.dataframe(
            table[["Cluster", "Planted share", "Reviewers", "Risk level"]],
            hide_index=True,
            use_container_width=True,
            height=330,
            on_select=_on_table_select,
            selection_mode="single-row",
            key="ring_table",
            column_config={
                "Planted share": st.column_config.ProgressColumn(format="percent", min_value=0.0, max_value=1.0),
            },
        )

    st.divider()
    _ring_detail(next(r for r in filtered if r.get("cluster_id") == selected_id), hide)
