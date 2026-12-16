"""Grace, the project mascot, drawn as a flat SVG so she can take different poses.

Colours and proportions follow the master render in github.com/smitkohale/grace
(assets/brand/grace-mascot.png): a cream square head with a teal streak, black bow, square
black eyes with amber pupils, teal cheek crosses, a black scarf with a teal diamond and a
curled tail with two glowing cubes. No Streamlit import, so it is unit-testable.
"""

from __future__ import annotations

import html

CREAM = "#FFF8F1"
HAIR = "#FBEDE2"
HAIR_EDGE = "#E3CFBF"
TEAL = "#0FA3A4"
TEAL_DARK = "#0B7F80"
GLOW = "#8EF6F5"
INK = "#2E2A27"
AMBER = "#FCC067"

# Shoulder angle of the free arm, in degrees clockwise from pointing right.
POSES = {
    "point-down": 38,  # toward something below and to her right, such as an input box
    "point-right": -8,
    "wave": -62,
    "idle": 100,
}


def grace_svg(pose: str = "idle", size: int = 140, flip: bool = False, label: str = "Grace, the guide") -> str:
    """Grace as inline SVG. flip mirrors her so she can point left."""
    angle = POSES.get(pose, POSES["idle"])
    mirror = ' transform="translate(220 0) scale(-1 1)"' if flip else ""
    arm = (
        f'<g transform="translate(136 163) rotate({angle})"><g class="grace-arm">'
        f'<rect x="-4" y="-6.5" width="40" height="13" rx="6.5" fill="{CREAM}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>'
        f'<circle cx="38" cy="0" r="8" fill="{CREAM}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>'
        f'<rect x="42" y="-3" width="13" height="6" rx="3" fill="{CREAM}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>'
        "</g></g>"
    )
    parts = [
        # tail and its cubes, behind everything
        f'<path d="M136 192 C172 200 200 182 196 146 L182 150 C184 172 166 180 138 178 Z" fill="{CREAM}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>',
        f'<path d="M188 160 C192 172 184 184 170 188 L166 180 C176 178 182 170 182 162 Z" fill="{TEAL}"/>',
        f'<rect class="grace-cube" x="196" y="124" width="10" height="10" rx="1.5" fill="{GLOW}" stroke="{TEAL}" stroke-width="1"/>',
        f'<rect class="grace-cube grace-cube-2" x="206" y="140" width="7" height="7" rx="1" fill="{GLOW}" stroke="{TEAL}" stroke-width="1"/>',
        # legs
        f'<rect x="86" y="194" width="20" height="28" rx="3" fill="{INK}"/><rect x="86" y="194" width="20" height="4" fill="{TEAL}"/>',
        f'<rect x="112" y="194" width="20" height="28" rx="3" fill="{INK}"/><rect x="112" y="194" width="20" height="4" fill="{TEAL}"/>',
        # body, scarf, the arm at her side
        f'<rect x="80" y="148" width="58" height="50" rx="6" fill="{CREAM}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>',
        f'<g transform="translate(84 163) rotate(100)"><rect x="-4" y="-6" width="26" height="12" rx="6" fill="{CREAM}" stroke="{HAIR_EDGE}" stroke-width="1.5"/></g>',
        f'<path d="M70 148 L150 148 L146 166 L109 184 L74 166 Z" fill="{INK}"/>',
        f'<path d="M74 160 L60 190 L80 178 Z" fill="{INK}"/>',
        f'<rect x="101" y="157" width="14" height="14" transform="rotate(45 108 164)" fill="none" stroke="{TEAL}" stroke-width="2.5"/>',
        '<rect x="138" y="154" width="7" height="9" rx="1" fill="none" stroke="#9a9590" stroke-width="1.6"/>',
        arm,
        # head
        f'<rect x="40" y="48" width="132" height="106" rx="12" fill="{CREAM}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>',
        # side locks
        f'<path d="M40 60 L22 132 L36 150 L50 100 Z" fill="{HAIR}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>',
        f'<path d="M34 92 L27 128 L34 136 L40 104 Z" fill="{TEAL}"/>',
        f'<path d="M170 60 L188 132 L176 150 L162 100 Z" fill="{HAIR}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>',
        # fringe with a jagged lower edge
        f'<path d="M36 96 L40 44 L172 44 L178 100 L164 108 L154 78 L138 110 L122 72 L100 106 L86 76 L64 114 L54 86 Z" fill="{HAIR}" stroke="{HAIR_EDGE}" stroke-width="1.5" stroke-linejoin="round"/>',
        # teal streak, bow, cross clip
        f'<path d="M140 44 L158 44 L186 150 L172 156 Z" fill="{TEAL}"/>',
        f'<path d="M166 42 L196 26 L202 60 L176 66 Z" fill="{INK}" stroke="{TEAL}" stroke-width="2"/>',
        f'<path d="M176 66 L206 78 L196 104 L172 86 Z" fill="{INK}" stroke="{TEAL}" stroke-width="2"/>',
        f'<g transform="rotate(20 166 78)"><rect x="156" y="74" width="20" height="7" rx="1.5" fill="{CREAM}"/><rect x="162.5" y="67.5" width="7" height="20" rx="1.5" fill="{CREAM}"/></g>',
        # ahoge
        f'<path d="M104 46 C98 28 108 14 128 8 L134 18 C118 24 112 32 116 46 Z" fill="{HAIR}" stroke="{HAIR_EDGE}" stroke-width="1.5"/>',
        f'<path d="M124 9.5 L128 8 L134 18 L129.5 20 Z" fill="{TEAL}"/>',
        # face
        f'<g class="grace-eyes"><rect x="78" y="112" width="18" height="25" rx="2.5" fill="{INK}"/>'
        f'<rect x="84" y="117" width="6" height="15" rx="1" fill="{AMBER}"/>'
        f'<rect x="120" y="112" width="18" height="25" rx="2.5" fill="{INK}"/>'
        f'<rect x="126" y="117" width="6" height="15" rx="1" fill="{AMBER}"/></g>',
        f'<path d="M62 141 h10 M67 136 v10" stroke="{TEAL}" stroke-width="3" stroke-linecap="round"/>',
        f'<path d="M144 141 h10 M149 136 v10" stroke="{TEAL}" stroke-width="3" stroke-linecap="round"/>',
    ]
    height = round(size * 236 / 220)
    return (
        f'<svg class="grace" width="{size}" height="{height}" viewBox="0 0 220 236" role="img" '
        f'aria-label="{html.escape(label)}" xmlns="http://www.w3.org/2000/svg">'
        f'<g class="grace-bob"><g{mirror}>{"".join(parts)}</g></g></svg>'
    )


def guide(message: str, *, title: str = "Grace", pose: str = "idle", size: int = 120,
          compact: bool = False, raw_html: bool = False) -> str:
    """Grace with a speech bubble. message is escaped unless raw_html is set."""
    body = message if raw_html else html.escape(message)
    cls = "guide guide-compact" if compact else "guide"
    return (
        f'<div class="{cls}"><div class="guide-figure">{grace_svg(pose, size)}</div>'
        f'<div class="bubble"><div class="bubble-title">{html.escape(title)}</div>'
        f'<div class="bubble-body">{body}</div></div></div>'
    )
