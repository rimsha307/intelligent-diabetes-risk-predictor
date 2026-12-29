import streamlit as st


def apply_styles():
    """Apply the application's custom CSS."""
    st.markdown(
        """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap');

:root {
    --ink: #12263a;
    --muted: #5b6b7b;
    --faint: #8a97a5;
    --line: #dde3ea;
    --paper: #f4f6f8;
    --card: #ffffff;
    --accent: #0e7c7b;
    --accent-dark: #0a5f5e;
    --accent-tint: #e8f4f4;
    --high: #b4432f;
    --high-tint: #fbefec;
    --low: #2f7d4f;
    --low-tint: #edf6f0;
    --warn: #b7791f;
}

html, body, [class*="css"], .stApp {
    font-family: 'IBM Plex Sans', sans-serif;
    color: var(--ink);
}
#MainMenu, footer, header {visibility: hidden;}
.stApp { background-color: var(--paper); }
.block-container {
    padding-top: 2.2rem;
    padding-bottom: 1.5rem;
    max-width: 1120px;
}

/* ---------- Title ---------- */
.title-wrap {
    padding-bottom: 18px;
    margin-bottom: 22px;
    border-bottom: 2px solid var(--accent);
}
.title-wrap h1 {
    font-family: 'Newsreader', serif;
    font-weight: 600;
    font-size: 36px;
    line-height: 1.1;
    letter-spacing: -0.01em;
    color: var(--ink);
    margin: 0 0 8px 0;
    padding: 0;
}
.title-wrap p {
    color: var(--muted);
    font-size: 15px;
    margin: 0;
    max-width: none;
    white-space: nowrap;
}

/* ---------- Panel headings ---------- */
.panel-title {
    font-family: 'Newsreader', serif;
    font-size: 21px;
    font-weight: 600;
    color: var(--ink);
    margin: 0 0 10px 0;
}
.group-label {
    font-size: 13px;
    font-weight: 600;
    color: var(--accent-dark);
    margin: 4px 0 8px 0;
    padding-bottom: 6px;
    border-bottom: 1px solid var(--line);
}

/* ---------- Form ---------- */
[data-testid="stForm"] {
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 24px 26px 26px 26px;
}
[data-testid="stNumberInput"] label p {
    font-weight: 500;
    color: var(--ink);
    font-size: 13px;
}
[data-testid="stNumberInput"] > div > div {
    border-radius: 6px;
    border: 1px solid #cdd5de;
    background: #fbfcfd;
    transition: border-color .15s ease, box-shadow .15s ease, background .15s ease;
}
[data-testid="stNumberInput"] input {
    color: var(--ink);
    font-weight: 500;
    font-variant-numeric: tabular-nums;
}
[data-testid="stNumberInput"] input::selection {
    background: var(--accent);
    color: #fff;
}
[data-testid="stNumberInput"] > div > div:focus-within {
    border-color: var(--accent);
    background: #fff;
    box-shadow: 0 0 0 3px rgba(14, 124, 123, .18);
}

/* ---------- Button ---------- */
.stFormSubmitButton > button {
    width: 100%;
    background-color: var(--accent);
    color: #fff;
    border: none;
    border-radius: 6px;
    padding: 11px 0;
    font-weight: 600;
    font-size: 15px;
    margin-top: 6px;
    transition: background-color .15s ease;
}
.stFormSubmitButton > button:hover { background-color: var(--accent-dark); color: #fff; }
.stFormSubmitButton > button:focus-visible { outline: 3px solid #7dd3d1; outline-offset: 2px; }

/* ---------- Result ---------- */
.empty-state {
    background: var(--card);
    border: 1px dashed #c4ccd6;
    border-radius: 10px;
    padding: 30px 24px;
    color: var(--muted);
    font-size: 14px;
    line-height: 1.65;
}
.result-card {
    background: var(--card);
    border: 1px solid var(--line);
    border-left: 6px solid var(--faint);
    border-radius: 10px;
    padding: 22px 24px;
}
.result-card.high { border-left-color: var(--high); background: var(--high-tint); }
.result-card.low  { border-left-color: var(--low);  background: var(--low-tint); }
.result-card h3 {
    font-family: 'Newsreader', serif;
    font-size: 27px;
    font-weight: 600;
    line-height: 1.15;
    margin: 0 0 8px 0;
    padding: 0;
}
.result-card.high h3 { color: var(--high); }
.result-card.low h3  { color: var(--low); }
.result-card p {
    color: var(--ink);
    opacity: .82;
    font-size: 14px;
    line-height: 1.6;
    margin: 0;
}

/* ---------- Reading rows ---------- */
.readings {
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 16px 20px 6px 20px;
    margin-top: 14px;
}
.readings-title {
    font-size: 13px;
    font-weight: 600;
    color: var(--muted);
    margin-bottom: 12px;
}
.reading { margin-bottom: 16px; }
.reading-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 13px;
    margin-bottom: 6px;
}
.reading-head .name { font-weight: 500; }
.reading-head .val  { color: var(--muted); font-variant-numeric: tabular-nums; }
.reading-head .val b { color: var(--ink); font-weight: 600; }
.track {
    position: relative;
    display: flex;
    height: 8px;
    border-radius: 4px;
    overflow: hidden;
    background: var(--line);
}
.track span:nth-child(1) { background: #b9dcc6; }
.track span:nth-child(2) { background: #ecd9a5; }
.track span:nth-child(3) { background: #e7b4a8; }
.marker-row { position: relative; height: 12px; }
.marker {
    position: absolute;
    top: 1px;
    width: 0; height: 0;
    transform: translateX(-50%);
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-bottom: 7px solid var(--ink);
}
.reading .status { font-size: 12px; color: var(--faint); }

/* ---------- Disclaimer ---------- */
.disclaimer {
    color: var(--faint);
    font-size: 12px;
    text-align: center;
    margin-top: 28px;
}

[data-testid="stElementContainer"]:has(iframe[height="0"]) {
    position: absolute;
    height: 0;
    margin: 0;
    overflow: hidden;
}

@media (max-width: 760px) {
    .title-wrap h1 { font-size: 28px; }
}
/* ---------- Form action button ---------- */

[data-testid="stFormSubmitButton"] button {
    width: 100%;
    min-height: 46px;
    padding: 0.65rem 1rem;
    background: var(--accent);
    color: #ffffff;
    border: 0;
    border-radius: 7px;
    font-size: 16px;
    font-weight: 600;
}

[data-testid="stFormSubmitButton"] button:hover {
    background: var(--accent-dark);
    color: #ffffff;
}

</style>
        """,
        unsafe_allow_html=True
    )
