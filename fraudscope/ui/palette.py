"""One palette for the whole app. Colour always encodes data, never decoration.

Tier colours are used for the same tier everywhere: charts, chips, network nodes.
Verdict colours are reserved for the classifier's output.
"""

INK = "#2a2522"
MUTED = "#6b625b"
GRID = "#ece4da"
NEUTRAL = "#a89e93"
ACCENT = "#0b7f80"

TIER_COLORS = {
    "Genuine": "#2f6f9f",
    "Planted: template": "#c2542d",
    "Planted: combinatorial": "#d49a1f",
    "Planted: paraphrased": "#7b4f9e",
    "Product": "#bdb3a8",
}

VERDICT_COLORS = {"fake": "#c0462f", "uncertain": "#b7811a", "genuine": "#2e7d5b"}

BAND_COLORS = {"Critical": "#c0462f", "High": "#e0a53a", "Medium": "#7fb3b3", "Low": "#cfc6bb"}

# Diverging scale for word attributions: blue lowers the fake score, red raises it.
ATTR_NEG = (47, 111, 159)
ATTR_POS = (194, 84, 45)


def tier_scale():
    import altair as alt

    return alt.Scale(domain=list(TIER_COLORS), range=list(TIER_COLORS.values()))


def band_scale():
    import altair as alt

    return alt.Scale(domain=list(BAND_COLORS), range=list(BAND_COLORS.values()))
