"""The CSS the native Streamlit theme can't express. Palette follows Grace, the mascot:
warm paper, charcoal ink, teal for anything interactive, amber for highlights."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,650;12..96,750&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap');
:root {
  --ink: #2a2522;
  --muted: #6b625b;
  --faint: #93897f;
  --line: #e6dccf;
  --paper: #faf6f1;
  --panel: #ffffff;
  --soft: #f3ece4;
  --teal: #0b7f80;
  --teal-bright: #0fa3a4;
  --teal-wash: #e3f3f2;
  --amber: #e0a53a;
  --amber-wash: #fdf2dc;
  --band: #f6ead0;
  --display: "Bricolage Grotesque", "IBM Plex Sans", system-ui, sans-serif;
}
[data-testid="stDecoration"] { display: none; }
.block-container { max-width: 1160px; padding-top: 4.5rem; padding-bottom: 4rem; }
h1, h2, h3 { font-family: var(--display) !important; letter-spacing: -0.01em; }

/* Hero */
.hero { position: relative; display: grid; grid-template-columns: 1fr auto; gap: 1.5rem; align-items: center;
        background: var(--panel); border: 1px solid var(--line); border-radius: 1.1rem; padding: 1.8rem 2rem 1.6rem;
        margin-bottom: 1.1rem; overflow: hidden; }
.hero::before { content: ""; position: absolute; inset: 0 auto 0 0; width: 6px; background: var(--teal-bright); }
.hero-kicker { display: inline-flex; align-items: center; gap: 0.45rem; font-size: 0.74rem; font-weight: 600;
               letter-spacing: 0.08em; text-transform: uppercase; color: var(--teal); background: var(--teal-wash);
               padding: 0.25rem 0.6rem; border-radius: 999px; margin-bottom: 0.8rem; }
.hero h1 { font-family: var(--display); font-size: 2.35rem; line-height: 1.08; font-weight: 750; margin: 0 0 0.6rem;
           padding: 0; letter-spacing: -0.025em; color: var(--ink); }
.hero h1 em { font-style: normal; color: var(--teal); }
.hero p { color: var(--muted); margin: 0 0 1rem; max-width: 40rem; line-height: 1.6; font-size: 1rem; }
.hero-links { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.hero-links a { font-size: 0.86rem; font-weight: 500; color: var(--ink); text-decoration: none; border: 1px solid var(--line);
                background: var(--paper); padding: 0.35rem 0.8rem; border-radius: 999px; transition: border-color 150ms, color 150ms; }
.hero-links a:hover { border-color: var(--teal); color: var(--teal); }
.hero-steps { display: flex; flex-wrap: wrap; gap: 0.4rem 1.4rem; margin-top: 1.1rem; padding-top: 1rem;
              border-top: 1px dashed var(--line); font-size: 0.86rem; color: var(--muted); }
.hero-steps b { font-family: var(--display); color: var(--teal); margin-right: 0.3rem; }
.hero-figure { align-self: end; margin-bottom: -1.7rem; }
@media (max-width: 760px) { .hero { grid-template-columns: 1fr; } .hero-figure { display: none; } .hero h1 { font-size: 1.8rem; } }

/* Tabs as a segmented nav */
.stTabs [data-baseweb="tab-list"] { gap: 0.3rem; background: var(--soft); border-radius: 0.8rem; padding: 0.3rem;
                                    width: fit-content; max-width: 100%; }
.stTabs [data-baseweb="tab"] { height: auto; padding: 0.5rem 1rem; border-radius: 0.6rem; font-weight: 500; color: var(--muted); }
.stTabs [data-baseweb="tab"] p { font-size: 0.93rem; }
.stTabs [aria-selected="true"] { background: var(--panel); color: var(--ink); box-shadow: 0 1px 2px #2a252218, 0 0 0 1px var(--line); }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }
.stTabs [data-baseweb="tab-panel"] { padding-top: 1.4rem; }
@media (max-width: 640px) {
  .stTabs [data-baseweb="tab-list"] { flex-wrap: wrap; width: 100%; overflow: visible; }
  .stTabs [data-baseweb="tab"] { flex: 1 1 auto; justify-content: center; padding: 0.45rem 0.6rem; }
}

.note { color: var(--muted); font-size: 0.88rem; line-height: 1.55; }
.mono { font-family: "IBM Plex Mono", ui-monospace, monospace; font-size: 0.85em; }
.section-kicker { font-size: 0.72rem; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: var(--teal); margin: 0.4rem 0 0.1rem; }

/* Grace and her speech bubble */
.guide { display: flex; align-items: flex-end; gap: 0.4rem; margin: 0.2rem 0 0.6rem; }
.guide-figure { flex: none; line-height: 0; }
.bubble { position: relative; background: var(--panel); border: 1.5px solid var(--ink); border-radius: 1rem;
          padding: 0.75rem 1rem 0.8rem; margin-bottom: 2.2rem; box-shadow: 3px 3px 0 var(--ink); max-width: 46rem;
          animation: bubble-in 260ms ease-out both; }
.bubble::before { content: ""; position: absolute; left: -11px; bottom: 16px; width: 18px; height: 18px; background: var(--panel);
                  border-left: 1.5px solid var(--ink); border-bottom: 1.5px solid var(--ink); transform: rotate(45deg) skew(8deg, 8deg); }
.bubble-title { font-family: var(--display); font-weight: 650; font-size: 0.95rem; color: var(--teal); margin-bottom: 0.2rem; }
.bubble-body { color: var(--ink); font-size: 0.95rem; line-height: 1.6; }
.bubble-body p { margin: 0 0 0.45rem; }
.bubble-body p:last-child { margin-bottom: 0; }
.bubble-body b { color: var(--ink); }
.guide-compact .bubble { margin-bottom: 1.6rem; }
.hl { background: var(--amber-wash); padding: 0 0.2rem; border-radius: 0.2rem; }
.swatch { display: inline-block; width: 0.7rem; height: 0.7rem; border-radius: 2px; margin: 0 0.15rem -0.05rem 0; }

.grace-bob { animation: grace-bob 3.4s ease-in-out infinite; }
.grace-eyes { transform-box: fill-box; transform-origin: center; animation: grace-blink 5s infinite; }
.grace-arm { animation: grace-point 1.6s ease-in-out infinite; }
.grace-cube { animation: grace-float 2.6s ease-in-out infinite; }
.grace-cube-2 { animation-delay: -1.1s; }
@keyframes grace-bob { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
@keyframes grace-blink { 0%, 93%, 100% { transform: scaleY(1); } 95% { transform: scaleY(0.1); } }
@keyframes grace-point { 0%, 100% { transform: translateX(0); } 50% { transform: translateX(4px); } }
@keyframes grace-float { 0%, 100% { transform: translateY(0); opacity: 1; } 50% { transform: translateY(-5px); opacity: 0.7; } }
@keyframes bubble-in { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) {
  .grace-bob, .grace-eyes, .grace-arm, .grace-cube, .bubble { animation: none; }
}

/* Story stepper */
.steps { display: flex; gap: 0.35rem; margin: 0 0 0.5rem; }
.step-dot { height: 6px; flex: 1; border-radius: 3px; background: var(--line); }
.step-dot.on { background: var(--teal-bright); }

/* Panels */
.panel { background: var(--panel); border: 1px solid var(--line); border-radius: 0.8rem; padding: 1.1rem 1.25rem; }
.panel p { margin: 0 0 0.5rem; color: var(--muted); font-size: 0.92rem; line-height: 1.55; }
.verdict-panel { border-left: 5px solid var(--line); }
.verdict-label { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.07em; color: var(--faint); margin-bottom: 0.3rem; font-weight: 600; }
.verdict { font-family: var(--display); font-size: 1.6rem; font-weight: 700; margin-bottom: 0.9rem; letter-spacing: -0.01em; }
.stress-score { font-family: var(--display); font-size: 1.3rem; font-weight: 650; margin-bottom: 0.5rem; font-variant-numeric: tabular-nums; }
.edited { font-size: 0.95rem; line-height: 1.6; color: var(--ink); }

/* Probability bar */
.prob-row { display: flex; justify-content: space-between; font-size: 0.85rem; color: var(--muted); margin-bottom: 0.4rem; }
.prob-row strong { color: var(--ink); font-weight: 600; font-variant-numeric: tabular-nums; }
.prob-track { position: relative; height: 12px; background: var(--soft); border-radius: 6px; overflow: hidden; }
.prob-band { position: absolute; top: 0; bottom: 0; background: var(--band); }
.prob-fill { position: absolute; top: 0; bottom: 0; left: 0; border-radius: 6px; transition: width 400ms ease; }
.prob-tick { position: absolute; top: 0; bottom: 0; width: 1px; background: #cdbb93; }
.prob-scale { display: flex; justify-content: space-between; font-size: 0.75rem; color: var(--faint); margin-top: 0.35rem; }

/* Word highlights */
.tok-text { font-size: 1rem; line-height: 2.05; color: var(--ink); background: var(--panel); border: 1px solid var(--line); border-radius: 0.8rem; padding: 0.85rem 1.05rem; }
.tok { border-radius: 3px; padding: 0.12rem 0; cursor: help; transition: outline-color 120ms; outline: 1px solid transparent; }
.tok:hover { outline-color: #2a252266; }
.legend { display: flex; flex-wrap: wrap; gap: 0.3rem 1rem; font-size: 0.8rem; color: var(--muted); margin: 0 0 0.5rem; }
.legend-item { display: inline-flex; align-items: center; gap: 0.35rem; }
.dot { width: 0.65rem; height: 0.65rem; border-radius: 2px; display: inline-block; }

/* Stat tiles */
.tiles { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 0.75rem; margin: 0.4rem 0 0.9rem; }
.tile { background: var(--panel); border: 1px solid var(--line); border-top: 4px solid; border-radius: 0.8rem; padding: 0.8rem 1rem; }
.tile-label { font-size: 0.74rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--faint); font-weight: 600; }
.tile-value { font-family: var(--display); font-size: 1.75rem; font-weight: 700; margin-top: 0.15rem; font-variant-numeric: tabular-nums; }
.tile-note { font-size: 0.8rem; color: var(--muted); margin-top: 0.1rem; }

.chip { display: inline-block; font-size: 0.75rem; font-weight: 500; padding: 0.1rem 0.5rem; border-radius: 999px; border: 1px solid; }

/* Callout for key findings */
.finding { border-left: 4px solid var(--amber); background: var(--amber-wash); padding: 0.75rem 1.05rem; border-radius: 0 0.7rem 0.7rem 0; margin: 0.4rem 0 1rem; color: var(--ink); }
.finding strong { color: var(--ink); }

/* Buttons and inputs: a touch more presence */
.stButton > button[kind="primary"] { font-weight: 600; padding: 0.5rem 1.3rem; box-shadow: 2px 2px 0 var(--ink); border: 1.5px solid var(--ink); }
.stButton > button[kind="primary"]:hover { transform: translate(-1px, -1px); box-shadow: 3px 3px 0 var(--ink); }
.stButton > button[kind="primary"]:active { transform: translate(1px, 1px); box-shadow: 1px 1px 0 var(--ink); }
.stTextArea textarea { font-size: 0.98rem; line-height: 1.55; }
</style>
"""
