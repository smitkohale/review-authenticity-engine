"""What Grace says on the groups page: a short story and answers to common questions.

Plain language for readers without a technical background. No Streamlit import, so the
question matching is unit-testable. Answers come from this fixed set of notes; Grace does
not call a language model.
"""

from __future__ import annotations

import re

from .palette import TIER_COLORS


def _swatch(label: str) -> str:
    return f'<span class="swatch" style="background:{TIER_COLORS[label]}"></span>'


def story(stats: dict) -> list[tuple[str, str]]:
    """Chapters as (title, html). stats comes from rings.overview."""
    return [
        (
            "Why look at groups at all?",
            "<p>Fake reviews are often posted by <b>groups of accounts working together</b>, sometimes paid "
            "to praise one product. A single fake review can look perfectly normal on its own.</p>"
            "<p>A group gives itself away: the same products, on the same days, often with similar wording. "
            "This page shows those groups.</p>",
        ),
        (
            "How were the groups found?",
            "<p>Picture a map where every reviewer is a dot. Two dots get joined when the accounts "
            "<b>reviewed the same product within a short time</b>, <b>wrote similar text</b>, or "
            "<b>reviewed many of the same products</b>.</p>"
            "<p>A standard method for finding communities in a network (called Louvain) then looks for "
            "tight knots on that map. Each knot is one group, which the charts call a <i>cluster</i>.</p>",
        ),
        (
            "What do the colours mean?",
            f"<p>{_swatch('Genuine')}<b>Blue</b> marks a real Amazon customer. The other colours mark fake "
            "reviews <b>we planted ourselves</b> to test the system: "
            f"{_swatch('Planted: template')}fill-in-the-blank spam, "
            f"{_swatch('Planted: combinatorial')}mix-and-match templates and "
            f"{_swatch('Planted: paraphrased')}reworded real reviews.</p>"
            "<p>Because we planted them, we have an answer key, so we can check whether the groups match it.</p>",
        ),
        (
            "What did it find?",
            f"<p>There are <span class='hl'>{stats['rings']:,} groups</span> holding "
            f"{stats['reviews']:,} reviews. In the typical group, "
            f"<span class='hl'>{stats['median_fake_ratio']:.0%}</span> of the accounts are fakes we planted, "
            f"and {stats['critical']:,} groups are at least 80% planted.</p>"
            "<p>That means the network method is good at pulling planted accounts together.</p>",
        ),
        (
            "One honest warning",
            "<p>These groups came from an older version of the project that <b>kept only groups where most "
            "accounts were planted</b>. It peeked at the answer key, so the numbers above look better than a "
            "fair test would.</p>"
            "<p>The code now ranks groups without peeking; re-running it on the full data will replace this "
            "list. The real-data results are in tab 3.</p>",
        ),
        (
            "Your turn",
            "<p><b>Click any dot in the chart, or any row in the list below</b>, to open that group. You'll "
            "see who's in it, which products they reviewed and what they wrote.</p>"
            "<p>Questions? Ask me on the right.</p>",
        ),
    ]


QUESTIONS: dict[str, tuple[tuple[str, ...], str]] = {
    "What is a review ring?": (
        ("ring", "group", "cluster", "community", "knot"),
        "<p>A review ring is a set of accounts that post reviews <b>together and on purpose</b>, usually to "
        "push one product's rating up or a rival's down. On this page each ring candidate is called a "
        "<i>cluster</i>: a set of accounts the network analysis grouped together.</p>",
    ),
    "How were the groups found?": (
        ("find", "found", "detect", "louvain", "algorithm", "method", "how did", "work"),
        "<p>Each pair of reviewers gets a link score from three clues: <b>timing</b> (same product, close "
        "together in time), <b>text</b> (how similar their reviews read) and <b>overlap</b> (how many of the "
        "same products they reviewed). Louvain, a community-detection method, then groups accounts that are "
        "much more linked to each other than to everyone else.</p>",
    ),
    "What does planted share mean?": (
        ("share", "planted", "percent", "%", "ratio", "fake share"),
        "<p>It is the fraction of accounts in a group that are <b>fakes we inserted ourselves</b>. 90% means "
        "9 in 10 members are our planted fakes. We know this from the answer key, so it measures how well "
        "the grouping worked; the model itself never sees it.</p>",
    ),
    "What do the colours mean?": (
        ("colour", "color", "blue", "orange", "purple", "yellow", "legend", "label"),
        f"<p>{_swatch('Genuine')}Blue: a real customer. {_swatch('Planted: template')}Orange: template spam. "
        f"{_swatch('Planted: combinatorial')}Yellow: mix-and-match templates. "
        f"{_swatch('Planted: paraphrased')}Purple: reworded real reviews. "
        "Grey squares in the network picture are products.</p>",
    ),
    "How do I read the network picture?": (
        ("network", "picture", "dot", "circle", "square", "line", "graph", "diagram", "map"),
        "<p>Each <b>circle is a reviewer</b> and each <b>square is a product</b>. A line means that reviewer "
        "reviewed that product. A ring looks like many circles all wired to the same few squares. Hover a "
        "circle to highlight everyone with the same label; scroll to zoom and drag to move around.</p>",
    ),
    "What does risk level mean?": (
        ("risk", "critical", "high", "medium", "low", "band", "level"),
        "<p>It is a quick label for the planted share: <b>Critical</b> is 80% or more, <b>High</b> 50 to 80%, "
        "<b>Medium</b> 25 to 50% and <b>Low</b> below 25%. On a real platform this would come from the "
        "model's suspicion score instead of an answer key.</p>",
    ),
    "Why do some reviews look like gibberish?": (
        ("gibberish", "garbled", "weird", "nonsense", "broken", "repeat", "strange", "loop"),
        "<p>The step that was meant to reword real reviews into convincing fakes was broken, so many of the "
        "purple reviews came out as word salad such as repeated words. Turn on <b>Hide garbled text</b> to "
        "hide them. Fixing this step is the next item on the project's list.</p>",
    ),
    "Are these real fake reviews?": (
        ("real", "actual", "synthetic", "genuine", "true", "amazon"),
        "<p>Partly. The blue reviews are <b>real Amazon Electronics reviews</b>. The fakes are synthetic and "
        "were added by us so we could measure the system. Real rings may behave differently, which is why "
        "tab 3 also tests on real fraud data from Yelp and Amazon.</p>",
    ),
    "Can I trust these numbers?": (
        ("trust", "accurate", "accuracy", "precision", "caveat", "bias", "reliable", "good"),
        "<p>Treat them as optimistic. This list only kept groups that were mostly planted, so every group "
        "here looks suspicious by construction. The fairer tests, including results on real Yelp and Amazon "
        "fraud data, are in tab 3.</p>",
    ),
}

FALLBACK = (
    "<p>I only know about this page, so I may not have an answer for that. Try one of the questions "
    "above, or ask about groups, colours, the network picture, risk levels or the garbled reviews.</p>"
)


def answer(question: str) -> tuple[str, str]:
    """Best matching (question, answer_html) for free text, or the fallback."""
    q = question.strip().lower()
    if not q:
        return "", FALLBACK
    if question in QUESTIONS:
        return question, QUESTIONS[question][1]
    words = set(re.findall(r"[a-z%]+", q))
    best, best_score = "", 0
    for title, (keys, _) in QUESTIONS.items():
        score = sum((k in q) if " " in k else (k in words or any(w.startswith(k) for w in words)) for k in keys)
        if score > best_score:
            best, best_score = title, score
    if not best:
        return "", FALLBACK
    return best, QUESTIONS[best][1]
