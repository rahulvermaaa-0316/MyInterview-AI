"""Streamlit screens for MyInterview AI."""

import html
import time

import streamlit as st
import streamlit.components.v1 as components

from ai_helpers import make_questions, score_interview
from avatar import create_interviewer, get_conversation_text, get_minutes_left
from auth import render_login, render_signup
from utils import clean_one_line, read_resume
from landing import render_landing

st.set_page_config(
    page_title="MyInterview AI",
    layout="centered",
)


view = st.query_params.get("view")
if view == "login":
    render_login()
    st.stop()
if view == "signup":
    render_signup()
    st.stop()
if view != "interview":
    render_landing()
    st.stop()
if (
    st.query_params.get("demo") != "1"
    and not st.session_state.get("authenticated_email")
):
    render_login()
    st.stop()

RAJ_AVATAR = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96">
<defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1">
<stop stop-color="#00F05A"/><stop offset="1" stop-color="#101713"/></linearGradient></defs>
<circle cx="48" cy="48" r="48" fill="url(#pg)"/>
<text x="48" y="62" text-anchor="middle" font-family="Manrope, Arial, sans-serif" font-size="42"
      font-weight="800" fill="#fff">R</text>
</svg>"""
USER_AVATAR = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96">
<circle cx="48" cy="48" r="48" fill="#151A17"/>
<circle cx="48" cy="34" r="14" fill="none" stroke="#00F05A" stroke-width="5"/>
<path d="M20 82c2-16 13-25 28-25s26 9 28 25" fill="none"
      stroke="#00F05A" stroke-width="5" stroke-linecap="round"/>
</svg>"""


def apply_dashboard_styles():
    # One product, one look: the dark and neon-green palette,
    # with the interview framed as a single centred chat card.
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        :root { --blue: #00F05A; --blue-dark: #00D94F; --lime: #00F05A; --navy: #F5F7F5;
                --slate: #929A94; --line: #252C27; --soft: #101713; --mint: #151A17;
                --card-w: 600px; --gutter: 28px; }
        html, body, [class*="st-"], button, input, textarea { font-family: "Inter", Arial, sans-serif; }
        [data-testid="stIconMaterial"], span[class*="material-symbols"], .material-symbols-rounded { font-family: "Material Symbols Rounded" !important; }
        [data-testid="stAppViewContainer"] {
            color: var(--navy);
            background:
                radial-gradient(760px 420px at 50% -8%, #e8f3e8 0%, rgba(232,243,232,0) 70%),
                linear-gradient(180deg, #f7f8f3 0%, #e8f3e8 100%);
        }
        [data-testid="stSidebar"] { display: none; }
        [data-testid="stHeader"] { background: transparent; pointer-events: none; }
        [data-testid="stToolbar"], [data-testid="stStatusWidget"], [data-testid="stDecoration"], [data-testid="stAppDeployButton"] { display: none !important; }
        [data-testid="stMainBlockContainer"] {
            position: relative; max-width: var(--card-w); margin: var(--gutter) auto 0;
            min-height: calc(100vh - var(--gutter) - 112px); padding: 0 22px 1.2rem;
            border-radius: 20px 20px 0 0; background: #fff;
            border: 1px solid var(--line); border-bottom: 0;
            box-shadow: 0 -2px 0 rgba(15,23,42,0), 0 4px 12px rgba(15, 23, 42, .04);
        }
        [data-testid="stMainBlockContainer"] > div > [data-testid="stVerticalBlock"] { gap: .6rem; }
        .st-key-cardhead { position: sticky; top: 0; z-index: 5; margin: 0 -22px 14px !important; padding: 22px 22px 22px !important; min-height: 88px !important; box-sizing: border-box; }
        .st-key-cardhead > div { padding: 0 !important; margin: 0 !important; }
        .st-key-cardhead::before { content: ""; position: absolute; z-index: -1; top: 0; bottom: 0; left: 0; width: calc(100% + 44px);
                                   background: rgba(255,255,255,.96); border-bottom: 1px solid var(--line); border-radius: 20px 20px 0 0; }
        .st-key-cardhead [data-testid="stMarkdownContainer"] > div, .st-key-cardhead .card-head { margin: 0; }
        .st-key-cardhead [data-testid="stMarkdownContainer"] p { margin: 0; }
        .st-key-cardhead [data-testid="stVerticalBlock"] { gap: .45rem; }
        .st-key-cardhead button { min-height: 32px; font-size: 12.5px; border-radius: 9px; }
        .card-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
        html { scroll-behavior: smooth; scroll-padding-bottom: 110px; }
        [data-testid="stMainBlockContainer"] { overflow-anchor: auto; }
        .st-key-chat-thread { gap: .65rem; padding: .2rem 0; overflow-anchor: auto; }
        .msg { display: flex; width: 100%; min-width: 0; align-items: flex-start; gap: 12px; margin: 5px 0; }
        .msg.me { flex-direction: row-reverse; }
        .av { display: grid; flex: 0 0 38px; width: 38px; height: 38px; place-items: center; border-radius: 50%;
              color: #fff; font-size: 15px; font-weight: 800; background: linear-gradient(180deg, #183d32, #102a24);
              box-shadow: 0 6px 14px rgba(24,61,50,.22); }
        .av.user { background: var(--mint); border: 1px solid var(--line); box-shadow: none; }
        .av.user svg { width: 18px; height: 18px; }
        .bubble { min-width: 0; max-width: min(82%, 660px); padding: 13px 16px; border-radius: 18px; border-bottom-left-radius: 6px;
                  background: var(--mint); border: 1px solid var(--line); color: var(--navy); font-size: 14.5px; line-height: 1.65;
                  overflow-wrap: anywhere; word-break: normal; }
        .msg.me .bubble { border-radius: 16px; border-bottom-right-radius: 5px; color: #fff; font-weight: 600; border: 0;
                  background: linear-gradient(180deg, #183d32 0%, #102a24 100%);
                  box-shadow: 0 8px 16px -4px rgba(16,42,36,.32), inset 0 1px 1px rgba(255,255,255,.3); }
        .bubble .who { margin-bottom: 4px; }
        .bubble.wait { padding: 12px 14px; }
        .msg.me .bubble { max-width: min(74%, 580px); }
        .brand { display: flex; align-items: center; gap: 11px; }
        .brand-mark { display: grid; width: 36px; height: 36px; place-items: center; border-radius: 10px;
                      background: var(--blue); box-shadow: 0 8px 20px rgba(24,61,50,.18); }
        .brand-mark svg { width: 20px; height: 20px; }
        .brand strong { display: block; color: var(--navy); font-size: 15px; font-weight: 800; letter-spacing: -.01em; line-height: 1.15; }
        .brand small { display: flex; align-items: center; gap: 6px; margin-top: 3px; color: var(--slate);
                       font-size: 10px; font-weight: 800; letter-spacing: .08em; }
        .brand small i { width: 7px; height: 7px; border-radius: 50%; background: var(--lime); box-shadow: 0 0 0 3px var(--mint); }
        .chip { display: inline-flex; align-items: center; gap: 8px; height: 34px; padding: 0 12px 0 7px;
                border: 1px solid var(--line); border-radius: 999px; background: var(--soft);
                color: var(--blue-dark); font-size: 12px; font-weight: 700; white-space: nowrap; max-width: 240px; overflow: hidden; text-overflow: ellipsis; }
        .chip span { display: grid; width: 22px; height: 22px; place-items: center; border-radius: 50%; background: var(--mint); flex: 0 0 22px; }
        .chip svg { width: 12px; height: 12px; }
        .intro { margin: 6px 0 2px; color: var(--slate); font-size: 14px; line-height: 1.6; }
        .minutes { display: inline-flex; align-items: center; gap: 7px; margin: 2px 0 10px; padding: 6px 11px;
                   border: 1px solid var(--line); border-radius: 999px; background: var(--soft);
                   color: var(--blue); font-size: 11.5px; font-weight: 700; }
        .minutes b { color: var(--navy); font-weight: 800; } .minutes svg { width: 13px; height: 13px; }
        [data-testid="stMain"] p, [data-testid="stMain"] li, [data-testid="stMain"] label, [data-testid="stMain"] h1,
        [data-testid="stMain"] h2, [data-testid="stMain"] h3, [data-testid="stMain"] [data-testid="stWidgetLabel"],
        [data-testid="stMain"] [data-testid="stMarkdownContainer"] { color: var(--navy); }
        [data-testid="stMain"] h1 { font-size: 24px; font-weight: 800; letter-spacing: -.5px; padding: 0; }
        [data-testid="stCaptionContainer"], [data-testid="stMain"] [data-testid="stCaptionContainer"] p { color: var(--slate); }
        [data-testid="stHorizontalBlock"] { align-items: center; }

        [data-testid="stChatMessage"] { margin: 0; padding: 0; gap: 10px; background: transparent; border: 0; box-shadow: none; }
        [data-testid="stChatMessage"] img { width: 2.15rem; height: 2.15rem; border-radius: 50%; object-fit: cover;
                                             border: 2px solid #fff; box-shadow: 0 0 0 1px var(--line), 0 6px 14px rgba(15,23,42,.08); }
        [data-testid="stChatMessageContent"] { padding: 11px 15px; max-width: 86%; border-radius: 16px; border-top-left-radius: 5px;
            background: var(--mint); border: 1px solid var(--line); }
        [data-testid="stChatMessage"] p { color: var(--navy); font-size: 14.5px; line-height: 1.55; margin: 0; }
        .who { display: block; margin: 0 0 3px; color: var(--blue); font-size: 10px; font-weight: 800; letter-spacing: .09em; }
        [class*="st-key-umsg"] [data-testid="stChatMessage"] { flex-direction: row-reverse; }
        [class*="st-key-umsg"] [data-testid="stChatMessageContent"] { border-radius: 16px; border-bottom-right-radius: 5px;
            background: linear-gradient(180deg, #183d32 0%, #102a24 100%); border: 0;
            box-shadow: 0 8px 16px -4px rgba(16,42,36,.32), inset 0 1px 1px rgba(255,255,255,.3); }
        [class*="st-key-umsg"] [data-testid="stChatMessage"] p { color: #fff; font-weight: 600; }
        .typing { display: inline-flex; align-items: center; gap: 4px; height: 20px; }
        .typing i { width: 6px; height: 6px; border-radius: 50%; background: #91a096; animation: pulse 1.4s ease-in-out infinite; }
        .typing i:nth-child(2) { animation-delay: .2s; } .typing i:nth-child(3) { animation-delay: .4s; }
        @keyframes pulse { 0%, 100% { opacity: .3; transform: scale(.85); } 50% { opacity: 1; transform: scale(1); } }

        [data-testid="stBottom"], [data-testid="stBottom"] > div { background: transparent; }
        [data-testid="stBottom"] { padding-bottom: var(--gutter); }
        [data-testid="stBottomBlockContainer"] { max-width: var(--card-w); margin: 0 auto; padding: 6px 18px 18px;
            background: #fff; border: 1px solid var(--line); border-top: 0; border-radius: 0 0 20px 20px;
            box-shadow: 0 30px 60px -24px rgba(16,42,36,.2); }
        [data-testid="stChatInput"] { border: 1px solid var(--line); border-radius: 14px; background: var(--soft); box-shadow: none; }
        [data-testid="stChatInput"]:focus-within { border-color: var(--blue); background: #fff; box-shadow: 0 0 0 3px rgba(183,243,107,.3); }
        [data-testid="stChatInput"] textarea { color: var(--navy); background: transparent; }
        [data-testid="stChatInput"] textarea::placeholder { color: #91a096; }
        [data-testid="stChatInput"] button { color: #102a24; background: var(--lime); border: 1px solid var(--lime); border-radius: 10px; }
        [data-testid="stChatInput"] button:hover { color: #102a24; background: #c4f783; border-color: #c4f783; }
        [data-testid="stChatInput"] button:disabled { color: #718274; background: #e8eee8; border-color: #e8eee8; }
        [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea { color: var(--navy); background: #fff; border-color: var(--line); }
        [data-testid="stTextInput"] input:focus, [data-testid="stTextArea"] textarea:focus {
            border-color: var(--blue); box-shadow: 0 0 0 3px rgba(183,243,107,.28);
        }

        [data-testid="stMain"] button { min-height: 38px; border-radius: 10px; border: 1px solid var(--line);
            color: var(--blue-dark); background: #fff; font-weight: 700; font-size: 13px;
            transition: border-color .18s ease, box-shadow .18s ease, transform .18s ease, color .18s ease; }
        [data-testid="stMain"] button:hover { border-color: var(--lime); box-shadow: 0 8px 18px rgba(16,42,36,.08); color: var(--blue-dark); transform: translateY(-1px); }
        [data-testid="stMain"] button[kind="primary"] { border-color: var(--lime); color: #102a24; background: var(--lime);
            box-shadow: 0 8px 20px rgba(105,151,59,.18); }
        [data-testid="stMain"] button[kind="primary"]:hover { border-color: #a6e85b; background: #a6e85b; color: #102a24; }
        [data-testid="stFileUploader"] section { border: 1px dashed var(--line); border-radius: 12px; background: var(--soft); }
        [data-testid="stMetric"], [data-testid="stExpander"] { border: 1px solid var(--line); border-radius: 12px; background: #fff; }
        [data-testid="stFileUploader"] section { border: 1px dashed var(--line); border-radius: 14px; background: var(--soft); padding: 1rem; }
        [data-testid="stFileUploader"] { margin-top: 18px; }
        .st-key-resume_continue { margin-top: 6px; }
        .interview-ready { margin: .25rem 0 1.1rem; padding: 1.25rem 1.35rem;
            border: 1px solid var(--line); border-radius: 16px; background: #151A17; }
        .interview-ready .eyebrow { color: var(--lime); font-size: .72rem; font-weight: 800;
            letter-spacing: .1em; text-transform: uppercase; }
        .interview-ready h1 { margin: .45rem 0 .35rem; color: var(--navy); font-size: 1.65rem; line-height: 1.2; }
        .interview-ready p { margin: 0; color: var(--slate); line-height: 1.6; }
        .question-preview { display: flex; align-items: flex-start; gap: .85rem; margin: .65rem 0;
            padding: .95rem 1rem; border: 1px solid var(--line); border-radius: 13px; background: #151A17; }
        .question-preview .number { display: grid; flex: 0 0 30px; width: 30px; height: 30px;
            place-items: center; border-radius: 9px; color: #090B0A; background: var(--lime);
            font-size: .78rem; font-weight: 800; }
        .question-preview p { margin: .2rem 0 0; color: var(--navy); font-size: .95rem; line-height: 1.55; }
        [data-testid="stDialog"] [role="dialog"] { color: var(--navy); background: #101713;
            border: 1px solid var(--line); border-radius: 20px; }
        [data-testid="stDialog"] [data-testid="stMarkdownContainer"] p { color: var(--slate); }
        .mode-choice { min-height: 158px; margin: .25rem 0 .9rem; padding: 1.15rem;
            border: 1px solid var(--line); border-radius: 15px; background: #151A17; }
        .mode-choice .mode-icon { display: grid; width: 38px; height: 38px; margin-bottom: .85rem;
            place-items: center; border-radius: 11px; color: #090B0A; background: var(--lime);
            font-size: 1.05rem; font-weight: 800; }
        .mode-choice h3 { margin: 0 0 .35rem; color: var(--navy); font-size: 1rem; }
        .mode-choice p { margin: 0; color: var(--slate); font-size: .84rem; line-height: 1.55; }
        [data-testid="stDialog"] button { min-height: 42px; }
        [data-testid="stFileUploader"] section * { color: var(--navy); }
        [data-testid="stFileUploader"] section small, [data-testid="stFileUploader"] section span { color: var(--slate); }
        [data-testid="stFileUploader"] section button { background: #fff; }
        [data-testid="stMain"] [data-testid="stWidgetLabel"] p { font-weight: 700; font-size: 13px; }
        [data-testid="stAlert"] { border: 1px solid var(--line); border-radius: 12px; background: var(--soft); color: var(--navy); }
        [data-testid="stAlert"] * { color: var(--navy); }
        [data-testid="stMetric"] { padding: 14px 16px; border: 1px solid var(--line); border-radius: 14px; background: var(--soft); }
        [data-testid="stMetricLabel"] p { color: var(--slate); font-size: 12px; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; }
        [data-testid="stMetricValue"] { color: var(--blue); font-weight: 800; letter-spacing: -.5px; }
        [data-testid="stExpander"], [data-testid="stExpander"] details { border: 1px solid var(--line) !important; border-radius: 14px; background: #fff; }
        [data-testid="stExpander"] summary { padding: .7rem 1rem; font-weight: 700; }
        [data-testid="stExpander"] summary:hover { color: var(--blue); }
        [data-testid="stMain"] h2, [data-testid="stMain"] h3 { font-size: 16px; font-weight: 800; letter-spacing: -.2px; margin-top: .4rem; padding: 0; }
        [data-testid="stMain"] [data-testid="stTextArea"] textarea { border-radius: 12px; font-size: 14px; }
        [data-testid="stMain"] [data-testid="stSpinner"] { color: var(--slate); }
        [data-testid="stLinkButton"] a { border-radius: 10px; border: 1px solid var(--line); color: var(--blue-dark); font-weight: 700; background: #fff; }
        .stHorizontalBlock [data-testid="stCaptionContainer"] { line-height: 1.45; }
        .candidate-summary { margin: 1rem 0; padding: 1.2rem; border: 1px solid var(--line); border-radius: 16px;
            background: linear-gradient(145deg, #fff, var(--soft)); box-shadow: 0 10px 26px rgba(16,42,36,.06); }
        .candidate-summary h3 { margin: 0 0 1rem; color: var(--blue-dark); font-size: 1rem; }
        .candidate-details { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
        .candidate-detail { min-width: 0; padding: .8rem; border: 1px solid var(--line); border-radius: 12px; background: #fff; }
        .candidate-detail-label { display: block; margin-bottom: .35rem; color: var(--slate); font-size: .72rem;
            font-weight: 800; letter-spacing: .06em; text-transform: uppercase; }
        .candidate-detail-value { display: block; color: var(--navy); font-size: .92rem; font-weight: 700;
            line-height: 1.45; overflow-wrap: anywhere; }
        .report-heading { margin: 0 0 1.25rem; }
        .report-eyebrow { color: var(--blue); font-size: .75rem; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; }
        .report-heading h1 { margin: .45rem 0; color: var(--navy); font-size: clamp(1.7rem, 3vw, 2.4rem); line-height: 1.15; }
        .report-heading p { margin: .25rem 0 0; color: var(--slate); overflow-wrap: anywhere; }
        .report-score-card { height: 100%; min-height: 168px; padding: 1.25rem; border: 1px solid var(--line);
            border-radius: 18px; background: #fff; box-shadow: 0 12px 30px rgba(16,42,36,.07); }
        .report-score-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
        .report-score-label { display: block; color: var(--slate); font-size: .76rem; font-weight: 800; letter-spacing: .07em; text-transform: uppercase; }
        .report-score-value { display: block; margin: .5rem 0 .85rem; color: var(--blue-dark); font-size: clamp(2rem, 5vw, 3rem);
            font-weight: 800; line-height: 1; letter-spacing: -.05em; }
        .report-score-track { height: 10px; overflow: hidden; border-radius: 999px; background: var(--mint); }
        .report-score-fill { height: 100%; border-radius: inherit; background: var(--lime); }
        .report-section { margin: 1.8rem 0; }
        .report-section h2 { margin: 0 0 .9rem; color: var(--blue-dark); font-size: 1.2rem; }
        .report-note { color: var(--slate); line-height: 1.65; }
        .report-response { margin: .75rem 0; padding: 1rem 1.1rem; border: 1px solid var(--line); border-radius: 14px;
            background: #fff; overflow-wrap: anywhere; }
        .report-response strong { display: block; margin-bottom: .35rem; color: var(--blue); font-size: .72rem;
            letter-spacing: .07em; text-transform: uppercase; }
        .report-response p { margin: 0; line-height: 1.65; }
        .evaluation-card { margin: .85rem 0; padding: 1.2rem; border: 1px solid var(--line); border-radius: 16px;
            background: #fff; box-shadow: 0 8px 22px rgba(16,42,36,.05); }
        .evaluation-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 1rem; }
        .evaluation-question { min-width: 0; margin: 0; color: var(--navy); font-size: 1rem; line-height: 1.55; overflow-wrap: anywhere; }
        .evaluation-score { flex: 0 0 auto; padding: .45rem .7rem; border-radius: 999px; background: var(--mint); color: var(--blue-dark); font-weight: 800; }
        .evaluation-card .report-score-track { margin: .9rem 0; height: 7px; }
        .feedback-columns { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 12px; }
        .report-list { margin: .4rem 0 0; padding-left: 1.2rem; }
        .report-list li { margin: .35rem 0; line-height: 1.55; overflow-wrap: anywhere; }
        .report-pills { display: flex; flex-wrap: wrap; gap: .55rem; }
        .report-pill { max-width: 100%; padding: .5rem .75rem; border: 1px solid var(--line); border-radius: 999px;
            background: var(--mint); color: var(--blue-dark); font-size: .88rem; font-weight: 700; overflow-wrap: anywhere; }
        .report-project { padding: 1.2rem; border: 1px solid var(--line); border-left: 4px solid var(--lime);
            border-radius: 14px; background: #fff; line-height: 1.7; overflow-wrap: anywhere; }
        [data-testid="stAppViewContainer"] { color: var(--navy); background: #090B0A; }
        [data-testid="stMainBlockContainer"] { background: #101713; border-color: var(--line); box-shadow: none; }
        .st-key-cardhead::before { background: rgba(16, 23, 19, .97); }
        [data-testid="stBottomBlockContainer"] { background: #101713; border-color: var(--line); box-shadow: none; }
        .brand-mark { background: var(--lime); box-shadow: none; }
        .brand-mark svg path, .brand-mark svg circle { stroke: #090B0A; fill: #090B0A; }
        .brand strong, .brand small, .chip, .chip span, .chip svg { color: var(--navy); }
        .chip { background: var(--mint); border-color: var(--line); }
        .chip span { background: #202922; }
        .chip svg { stroke: var(--lime); }
        .av { background: #202922; box-shadow: none; }
        .av.user { background: #202922; border-color: var(--line); }
        .bubble, [data-testid="stChatMessageContent"] { background: #151A17; border-color: var(--line); color: var(--navy); }
        .msg.me .bubble, [class*="st-key-umsg"] [data-testid="stChatMessageContent"] {
            background: #202922; color: var(--navy); box-shadow: none;
        }
        [class*="st-key-umsg"] [data-testid="stChatMessage"] p { color: var(--navy); }
        [data-testid="stMain"] p, [data-testid="stMain"] li, [data-testid="stMain"] label,
        [data-testid="stMain"] h1, [data-testid="stMain"] h2, [data-testid="stMain"] h3,
        [data-testid="stMain"] [data-testid="stWidgetLabel"],
        [data-testid="stMain"] [data-testid="stMarkdownContainer"] { color: var(--navy); }
        .candidate-summary, .candidate-detail, .report-score-card, .report-response,
        .evaluation-card, .report-project, .mini-box, .dashboard-card, .skills,
        .recommendation, .comparison, .step-visual, .browser, .question-card {
            background: #151A17; border-color: var(--line); box-shadow: none;
        }
        .candidate-summary h3, .candidate-detail-value, .report-heading h1,
        .report-section h2, .evaluation-question { color: var(--navy); }
        .report-score-value { color: var(--lime); }
        .report-score-track { background: #252C27; }
        .report-score-fill { background: var(--lime); }
        .evaluation-score, .report-pill, .minutes, .chip, .demo-label {
            color: var(--navy); background: #202922; border-color: var(--line);
        }
        .report-project { border-left-color: var(--lime); }
        [data-testid="stMetric"], [data-testid="stExpander"], [data-testid="stExpander"] details,
        [data-testid="stFileUploader"] section, [data-testid="stForm"] {
            color: var(--navy); background: #151A17; border-color: var(--line);
        }
        [data-testid="stFileUploader"] section *, [data-testid="stExpander"] summary,
        [data-testid="stMetricLabel"] p, [data-testid="stMetricValue"] { color: var(--navy); }
        [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea,
        [data-testid="stChatInput"] { color: var(--navy); background: #090B0A; border-color: var(--line); }
        [data-testid="stTextInput"] input:focus, [data-testid="stTextArea"] textarea:focus,
        [data-testid="stChatInput"]:focus-within { border-color: var(--lime); box-shadow: 0 0 0 2px rgba(0, 240, 90, .14); }
        [data-testid="stChatInput"] textarea { color: var(--navy); background: transparent; }
        [data-testid="stMain"] button, [data-testid="stLinkButton"] a {
            color: var(--navy); background: #151A17; border-color: var(--line); box-shadow: none;
        }
        [data-testid="stMain"] button:hover, [data-testid="stLinkButton"] a:hover {
            color: var(--navy); background: #202922; border-color: #3A473E; box-shadow: none;
        }
        [data-testid="stMain"] button[kind="primary"], [data-testid="stChatInput"] button {
            color: #090B0A; background: var(--lime); border-color: var(--lime); box-shadow: none;
        }
        [data-testid="stMain"] button[kind="primary"]:hover, [data-testid="stChatInput"] button:hover {
            color: #090B0A; background: #00D94F; border-color: #00D94F;
        }
        [data-testid="stMain"] [data-testid="stFileUploader"] section {
            border-color: var(--line); background: #101713;
            transition: border-color .18s ease, background-color .18s ease;
        }
        [data-testid="stMain"] [data-testid="stFileUploader"] section:hover {
            border-color: var(--lime); background: #151A17;
        }
        [data-testid="stMain"] [data-testid="stFileUploader"] section button {
            color: var(--navy); background: #202922; border: 1px solid var(--line);
            box-shadow: none; transform: none;
        }
        [data-testid="stMain"] [data-testid="stFileUploader"] section button:hover {
            color: #090B0A; background: var(--lime); border-color: var(--lime);
            box-shadow: none; transform: none;
        }
        [data-testid="stMain"] [data-testid="stFileUploader"] section button:focus-visible {
            outline: 2px solid var(--lime); outline-offset: 2px;
        }
        [data-testid="stAlert"] { color: var(--navy); background: #151A17; border-color: var(--line); }
        [data-testid="stAlert"] * { color: var(--navy); }
        [data-testid="stSpinner"] { color: var(--lime); }
        .minutes svg { stroke: var(--lime); }
        @media (max-width: 640px) {
            :root { --gutter: 0px; --card-w: 100%; }
            [data-testid="stMainBlockContainer"] { max-width: 100%; min-height: 100vh; height: auto; border-radius: 0; border: 0; }
            [data-testid="stBottomBlockContainer"] { padding: 6px 12px 14px; }
            .st-key-cardhead { min-height: 72px !important; padding: 16px 14px !important; }
            .st-key-cardhead .chip, .st-key-cardhead .brand small { display: none; }
            .st-key-cardhead [data-testid="stHorizontalBlock"] {
                flex-wrap: nowrap !important;
                gap: .5rem;
            }
            .st-key-cardhead [data-testid="stColumn"]:first-child {
                flex: 1 1 0% !important;
                min-width: 0;
                width: 0 !important;
            }
            .st-key-cardhead [data-testid="stColumn"]:last-child {
                flex: 0 0 110px !important;
                min-width: 0 !important;
                max-width: 110px !important;
                width: 110px !important;
            }
            .st-key-cardhead button { padding: 0 .35rem; font-size: 10px; white-space: nowrap; }
            .candidate-details, .feedback-columns { grid-template-columns: 1fr; }
            .interview-ready { padding: 1rem; }
            .interview-ready h1 { font-size: 1.4rem; }
            .mode-choice { min-height: auto; }
            .report-score-grid { grid-template-columns: 1fr; }
            .candidate-summary, .evaluation-card, .report-score-card { padding: 1rem; }
            .evaluation-top { gap: .6rem; }
            .evaluation-score { padding: .4rem .55rem; font-size: .88rem; }
            .msg { gap: 8px; }
            .av { flex-basis: 32px; width: 32px; height: 32px; }
            .bubble, .msg.me .bubble { max-width: calc(100% - 40px); padding: 11px 13px; font-size: 14px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    if st.session_state.get("step") in ("video", "text", "scorecard"):
        st.markdown("<style>:root { --card-w: 960px; }</style>", unsafe_allow_html=True)


def clear_session():
    # Return every saved value to a fresh Screen 1 state.
    account_email = st.session_state.get("authenticated_email")
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    if account_email:
        st.session_state.authenticated_email = account_email
    st.session_state.step = "name"
    st.session_state.chat = [
        {
            "who": "assistant",
            "text": "Hi! What's your name?",
            "typing_pending": True,
        }
    ]
    st.session_state.minutes_left = None
    st.session_state.minutes_checked = False


def initialise_session():
    # Fill session defaults only when this browser tab is first opened.
    if "step" not in st.session_state:
        clear_session()


def show_topbar():
    # Keep the brand, account, and navigation action on one aligned header row.
    account_email = st.session_state.get("authenticated_email")
    with st.container(key="cardhead"):
        brand, action = st.columns([3.2, 1], gap="small")
        with brand:
            st.markdown(
                f"""
                <div class="card-head">
                    <div class="brand">
                        <span class="brand-mark">
                            <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                                <path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/>
                                <path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/>
                                <circle cx="12" cy="12" r="2" fill="white"/>
                            </svg>
                        </span>
                        <span><strong>MyInterview AI</strong><small><i></i>RAJ IS ONLINE</small></span>
                    </div>
                    <div class="chip"><span>
                        <svg viewBox="0 0 24 24" fill="none" stroke="#00F05A" stroke-width="2" stroke-linecap="round">
                            <circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></svg></span>{html.escape(str(account_email or "Guest demo"))}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        if account_email:
            with action:
                if st.button("Log out", use_container_width=True, key="topbar_logout"):
                    clear_session()
                    st.session_state.pop("authenticated_email", None)
                    st.query_params.clear()
                    st.query_params["view"] = "login"
                    st.rerun()
        else:
            with action:
                if st.session_state.step in ("text", "video"):
                    if st.button(
                        "Back",
                        use_container_width=True,
                        key=f"{st.session_state.step}_back",
                    ):
                        st.session_state.step = "choose"
                        st.rerun()
                elif st.button("Back to home", use_container_width=True, key="demo_home"):
                    clear_session()
                    st.query_params.clear()
                    st.rerun()


def show_hero():
    # Short intro line inside the card.
    st.markdown(
        '<p class="intro">Your Personal AI Interview Partner · Practice with an AI video interviewer.</p>',
        unsafe_allow_html=True,
    )


USER_ICON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="#183d32" stroke-width="2" stroke-linecap="round">'
    '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></svg>'
)


def raj_html(body):
    # One Raj bubble: monogram avatar, name line, then the message body.
    return (
        '<div class="msg ai"><div class="av">R</div><div class="bubble">'
        '<span class="who">Raj · MyInterview AI</span>' + body + "</div></div>"
    )


def user_html(text):
    # One user bubble on the right with the user icon.
    return (
        '<div class="msg me"><div class="av user">' + USER_ICON + "</div>"
        '<div class="bubble">' + html.escape(text) + "</div></div>"
    )


def show_raj_message(text, animate=True):
    # Show typing dots for a moment before a newly sent message.
    slot = st.empty()
    if animate:
        slot.markdown(
            raj_html('<span class="typing"><i></i><i></i><i></i></span>'),
            unsafe_allow_html=True,
        )
        time.sleep(1.4)
    slot.markdown(raj_html(html.escape(text)), unsafe_allow_html=True)


def check_free_minutes():
    # Check Beyond Presence once and keep the result for this session.
    if not st.session_state.get("minutes_checked", False):
        with st.spinner("Checking free avatar minutes..."):
            st.session_state.minutes_left = get_minutes_left()
        st.session_state.minutes_checked = True


def show_minutes():
    # Show a number, unknown, or the low-minutes warning.
    minutes = st.session_state.get("minutes_left")
    shown = int(minutes) if isinstance(minutes, (int, float)) else "unknown"
    st.markdown(
        f"""
        <div class="minutes"><svg viewBox="0 0 24 24" fill="none" stroke="#183d32" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>
        Free avatar minutes left this month: <b>{shown}</b></div>
        """,
        unsafe_allow_html=True,
    )
    if isinstance(minutes, (int, float)) and int(minutes) < 2:
        st.warning(
            "The free avatar minutes for this month are used up. "
            "You can still practise in Text mode."
        )


def show_chat():
    # Display chat history in the order it was added.
    with st.container(key="chat-thread"):
        for message in st.session_state.chat:
            if message["who"] == "assistant":
                animate = message.pop("typing_pending", False)
                show_raj_message(message["text"], animate=animate)
            elif message["who"] == "user":
                st.markdown(user_html(message["text"]), unsafe_allow_html=True)
            else:
                st.chat_message(message["who"]).write(message["text"])


def show_candidate_summary(resume_filename):
    """Show collected candidate details with safe wrapping for long values."""
    name = html.escape(str(st.session_state.get("name") or "Not provided"))
    role = html.escape(str(st.session_state.get("role") or "Not provided"))
    resume = html.escape(str(resume_filename or "Not uploaded yet"))
    st.markdown(
        f"""
        <section class="candidate-summary" aria-label="Candidate details">
            <h3>Candidate details</h3>
            <div class="candidate-details">
                <div class="candidate-detail">
                    <span class="candidate-detail-label">Candidate</span>
                    <span class="candidate-detail-value">{name}</span>
                </div>
                <div class="candidate-detail">
                    <span class="candidate-detail-label">Target role</span>
                    <span class="candidate-detail-value">{role}</span>
                </div>
                <div class="candidate-detail">
                    <span class="candidate-detail-label">Resume</span>
                    <span class="candidate-detail-value">{resume}</span>
                </div>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def show_name_screen():
    # Collect the user's name and begin the interview.
    show_hero()
    check_free_minutes()
    show_minutes()
    show_chat()
    submitted = st.chat_input("Type your name and press Enter")
    if submitted is not None:
        if not submitted.strip():
            st.error("Please type your name so I know what to call you.")
            return
        st.session_state.name = clean_one_line(submitted, 40)
        st.session_state.chat.append({"who": "user", "text": st.session_state.name})
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": (
                    f"Nice to meet you, {st.session_state.name}! "
                    "Which role are you applying for?"
                ),
                "typing_pending": True,
            }
        )
        st.session_state.step = "role"
        st.rerun()


def show_role_screen():
    # Collect the role while keeping earlier chat messages visible.
    show_hero()
    show_minutes()
    show_chat()
    st.caption("For example: AI Engineer, Software Developer")
    submitted = st.chat_input("Type the role, for example AI Engineer")
    if submitted is not None:
        if not submitted.strip():
            st.error("Please type the role you are applying for.")
            return
        st.session_state.role = clean_one_line(submitted, 60)
        st.session_state.chat.append({"who": "user", "text": st.session_state.role})
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": "Great. Please upload your resume as a PDF.",
                "typing_pending": True,
            }
        )
        st.session_state.step = "resume"
        st.rerun()


def show_resume_screen():
    # Read the PDF and ask Groq to prepare three questions.
    show_hero()
    show_minutes()
    show_chat()
    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"],
    )
    show_candidate_summary(uploaded.name if uploaded is not None else None)
    if st.button("Continue", disabled=uploaded is None, key="resume_continue"):
        try:
            with st.spinner("Reading your resume..."):
                resume_text = read_resume(uploaded)
            st.session_state.resume_text = resume_text
            st.session_state.resume_filename = uploaded.name
        except Exception as error:
            st.error(str(error))
            return
        try:
            with st.spinner("Writing your interview questions..."):
                questions = make_questions(st.session_state.role, resume_text)
        except Exception as error:
            st.error(str(error))
            st.button("Try again", key="try_questions")
            return
        st.session_state.questions = questions
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": f"Your 3 questions are ready, {st.session_state.name}.",
            }
        )
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": "How would you like to take the interview?",
                "typing_pending": True,
            }
        )
        st.session_state.step = "choose"
        st.rerun()
    st.caption(
        "Your resume text is sent to an AI service to write your questions. "
        "This app does not store it anywhere."
    )


@st.dialog("Choose your interview format", width="small", dismissible=False)
def show_interview_mode_dialog():
    st.write(
        "Your personalized questions are ready. Choose how you would like to practice."
    )
    minutes = st.session_state.get("minutes_left")
    blocked = isinstance(minutes, int) and minutes < 2
    video_clicked = False
    text_clicked = False

    left, right = st.columns(2)
    with left:
        st.markdown(
            """
            <div class="mode-choice">
                <span class="mode-icon">01</span>
                <h3>Video interview</h3>
                <p>Speak your answers with your AI interviewer. Allow microphone access when prompted.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        video_clicked = st.button(
            "Start video interview",
            type="primary",
            disabled=blocked,
            use_container_width=True,
            key="choose_video_mode",
        )
        if blocked:
            st.caption("Video practice is unavailable because this month's free avatar minutes are used up.")
        else:
            st.caption("Uses up to 3 free avatar minutes.")
    with right:
        st.markdown(
            """
            <div class="mode-choice">
                <span class="mode-icon">02</span>
                <h3>Text interview</h3>
                <p>Answer the same three questions by typing. No microphone or camera is needed.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        text_clicked = st.button(
            "Use text mode",
            use_container_width=True,
            key="choose_text_mode",
        )

    if video_clicked:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                agent_id = create_interviewer(
                    st.session_state.name,
                    st.session_state.role,
                    st.session_state.questions,
                )
        except Exception as error:
            st.error(str(error))
            return
        st.session_state.agent_id = agent_id
        st.session_state.mode = "video"
        st.session_state.step = "video"
        st.rerun()

    if text_clicked:
        st.session_state.mode = "text"
        st.session_state.step = "text"
        st.rerun()


def show_choose_screen():
    questions = st.session_state.questions
    st.markdown(
        """
        <section class="interview-ready">
            <span class="eyebrow">Interview preparation complete</span>
            <h1>Your interview is ready</h1>
            <p>Review your details and personalized questions, then choose video or text practice.</p>
        </section>
        """,
        unsafe_allow_html=True,
    )
    show_candidate_summary(st.session_state.get("resume_filename"))
    st.markdown("### Your interview questions")
    for index, question in enumerate(questions, start=1):
        st.markdown(
            f"""
            <div class="question-preview">
                <span class="number">{index:02d}</span>
                <p>{html.escape(str(question))}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    show_interview_mode_dialog()


def show_video_screen():
    # Embed the selected interviewer and offer a direct link.
    st.title(f"Your interview, {st.session_state.name}")
    st.write(
        "Allow your microphone when your browser asks. "
        "The interviewer will greet you and ask 2 short questions, one at a time. "
        "Speak your answer, then wait for the next question. "
        "The interview lasts about two minutes and ends by itself after at most 3 minutes."
    )
    agent_id = st.session_state.agent_id
    html = (
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>'
    )
    components.html(html, height=620)
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview", type="primary"):
        st.session_state.step = "scoring"
        st.rerun()


def show_text_screen():
    # Collect each answer in a text box.
    st.title(f"Text interview for {st.session_state.role}")
    st.write("Answer each question in a few sentences.")
    answers = []
    for index, question in enumerate(st.session_state.questions):
        st.markdown(f"**Question {index + 1} of 3: {question}**")
        answers.append(
            st.text_area(
                f"Answer {index + 1}",
                height=150,
                placeholder="Type your answer here",
                label_visibility="collapsed",
                key=f"text_answer_{index}",
            )
        )
    if st.button("Submit my answers", type="primary"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        st.session_state.answers = [answer.strip() for answer in answers]
        st.session_state.step = "scoring"
        st.rerun()


def build_text_conversation():
    # Convert text answers into the format sent to the Groq scorer.
    lines = []
    for index, (question, answer) in enumerate(
        zip(st.session_state.questions, st.session_state.answers)
    ):
        lines.append(f"Question {index + 1}: {question}")
        lines.append(f"Answer {index + 1}: {answer}")
    return "\n".join(lines)


def show_scoring_screen():
    # Fetch a video transcript when needed, then score both modes.
    if st.session_state.mode == "video":
        try:
            with st.spinner("Collecting what was said in your interview..."):
                conversation = get_conversation_text(st.session_state.agent_id)
            st.session_state.conversation_text = conversation
        except Exception as error:
            st.error(str(error))
            left, right = st.columns(2)
            with left:
                if st.button("Try again"):
                    st.rerun()
            with right:
                if "I didn't hear" in str(error):
                    if st.button("Try the video interview again"):
                        st.session_state.step = "choose"
                        st.rerun()
                elif st.button("Use text mode"):
                    st.session_state.mode = "text"
                    st.session_state.answers = ["", "", ""]
                    st.session_state.step = "text"
                    st.rerun()
            if "I didn't hear" not in str(error):
                if st.button("Use text mode", key="score_text_fallback"):
                    st.session_state.mode = "text"
                    st.session_state.answers = ["", "", ""]
                    st.session_state.step = "text"
                    st.rerun()
            return
    else:
        conversation = build_text_conversation()
    try:
        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state.role,
                st.session_state.resume_text,
                st.session_state.questions,
                conversation,
            )
    except Exception as error:
        st.error(str(error))
        if st.button("Try again", key="try_scoring"):
            st.rerun()
        return
    st.session_state.result = result
    st.session_state.step = "scorecard"
    st.rerun()


def show_scorecard_screen():
    # Present only the values and feedback saved by the evaluation flow.
    result = st.session_state.get("result") or {}
    name = html.escape(str(st.session_state.get("name") or "Candidate"))
    role = html.escape(str(st.session_state.get("role") or ""))

    def bounded_score(value, maximum):
        if not isinstance(value, (int, float)):
            return None
        return max(0, min(maximum, int(value)))

    def score_card(label, value, maximum, suffix):
        score = bounded_score(value, maximum)
        if score is None:
            body = '<p class="report-note">Not available for this interview.</p>'
        else:
            body = (
                f'<strong class="report-score-value">{score}'
                f'<small> {html.escape(suffix)}</small></strong>'
                f'<div class="report-score-track" role="progressbar" '
                f'aria-label="{html.escape(label)}" aria-valuemin="0" '
                f'aria-valuemax="{maximum}" aria-valuenow="{score}">'
                f'<div class="report-score-fill" style="width:{score / maximum * 100}%"></div></div>'
            )
        return (
            f'<section class="report-score-card"><span class="report-score-label">'
            f'{html.escape(label)}</span>{body}</section>'
        )

    st.markdown(
        f"""
        <header class="report-heading">
            <span class="report-eyebrow">Interview assessment</span>
            <h1>Your interview report</h1>
            <p>{name}{f" · {role}" if role else ""}</p>
        </header>
        <div class="report-score-grid">
            {score_card("Overall interview score", result.get("interview_score"), 100, "/ 100")}
            {score_card("Resume fit", result.get("resume_fit_percent"), 100, "%")}
        </div>
        """,
        unsafe_allow_html=True,
    )

    answers = result.get("answers")
    answers = answers if isinstance(answers, list) else []
    scored_answers = []
    for index, answer in enumerate(answers):
        if not isinstance(answer, dict):
            continue
        score = bounded_score(answer.get("score"), 10)
        if score is not None:
            scored_answers.append((index, answer, score))

    strongest_score = max((item[2] for item in scored_answers), default=None)
    strongest_answers = [
        item for item in scored_answers
        if item[2] == strongest_score and strongest_score is not None and item[2] > 0
    ]
    st.markdown('<section class="report-section"><h2>Strongest responses</h2></section>', unsafe_allow_html=True)
    if strongest_answers:
        for index, answer, score in strongest_answers:
            question = html.escape(str(answer.get("question") or f"Question {index + 1}"))
            summary = html.escape(str(answer.get("summary") or "No response summary is available."))
            st.markdown(
                f"""
                <article class="report-response">
                    <strong>Highest-scoring response · {score}/10</strong>
                    <p class="evaluation-question">{question}</p>
                    <p>{summary}</p>
                </article>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.info("No scored response is available to identify a strongest answer.")

    st.markdown('<section class="report-section"><h2>Question-by-question feedback</h2></section>', unsafe_allow_html=True)
    if not answers:
        st.info("No question-level feedback is available for this interview.")
    for index, answer in enumerate(answers):
        if not isinstance(answer, dict):
            continue
        question = html.escape(str(answer.get("question") or f"Question {index + 1}"))
        score = bounded_score(answer.get("score"), 10)
        summary_text = str(answer.get("summary") or "").strip()
        summary = html.escape(summary_text) if summary_text else "No response summary is available."
        score_label = f"{score}/10" if score is not None else "Not scored"
        score_visual = ""
        if score is not None:
            score_visual = (
                f'<div class="report-score-track" role="progressbar" '
                f'aria-label="Question {index + 1} score" aria-valuemin="0" '
                f'aria-valuemax="10" aria-valuenow="{score}">'
                f'<div class="report-score-fill" style="width:{score / 10 * 100}%"></div></div>'
            )
        missing = answer.get("missing")
        missing = missing if isinstance(missing, list) else []
        missing_items = [html.escape(str(point)) for point in missing if str(point).strip()]
        missing_content = (
            "<ul class=\"report-list\">"
            + "".join(f"<li>{point}</li>" for point in missing_items)
            + "</ul>"
            if missing_items
            else '<p class="report-note">No specific improvement points were returned for this answer.</p>'
        )
        st.markdown(
            f"""
            <article class="evaluation-card">
                <div class="evaluation-top">
                    <h3 class="evaluation-question">Q{index + 1}. {question}</h3>
                    <span class="evaluation-score">{score_label}</span>
                </div>
                {score_visual}
                <div class="feedback-columns">
                    <div class="report-response">
                        <strong>Response summary</strong>
                        <p>{summary}</p>
                    </div>
                    <div class="report-response">
                        <strong>Areas to improve</strong>
                        {missing_content}
                    </div>
                </div>
            </article>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<section class="report-section"><h2>Resume skill gaps</h2></section>', unsafe_allow_html=True)
    skills = result.get("missing_skills")
    skills = skills if isinstance(skills, list) else []
    skills = [html.escape(str(skill)) for skill in skills if str(skill).strip()]
    if skills:
        st.markdown(
            '<div class="report-pills">'
            + "".join(f'<span class="report-pill">{skill}</span>' for skill in skills)
            + "</div>",
            unsafe_allow_html=True,
        )
    else:
        st.info("No resume skill gaps were returned for this interview.")

    st.markdown('<section class="report-section"><h2>Project suggestion</h2></section>', unsafe_allow_html=True)
    project_idea = str(result.get("project_idea") or "").strip()
    if project_idea:
        st.markdown(
            f'<div class="report-project">{html.escape(project_idea)}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.info("No project suggestion was returned for this interview.")

    if st.button("Start New Interview", type="primary"):
        clear_session()
        st.rerun()


initialise_session()
apply_dashboard_styles()
show_topbar()

if st.session_state.step == "name":
    show_name_screen()
elif st.session_state.step == "role":
    show_role_screen()
elif st.session_state.step == "resume":
    show_resume_screen()
elif st.session_state.step == "choose":
    show_choose_screen()
elif st.session_state.step == "video":
    show_video_screen()
elif st.session_state.step == "text":
    show_text_screen()
elif st.session_state.step == "scoring":
    show_scoring_screen()
elif st.session_state.step == "scorecard":
    show_scorecard_screen()
