"""
Voyager AI — Autonomous Travel Intelligence & Planning Platform
Design: Trava AI / Modern SaaS 3-Column Dashboard
Compatible with: graph.py + agents.py + state.py (LangGraph 7-Agent Architecture)
"""

import os
import uuid
import glob
from datetime import datetime

import streamlit as st
from langchain_core.messages import HumanMessage
from langgraph.types import Command

from graph import app

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Voyager AI · Autonomous Travel Intelligence",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# GLOBAL CSS — Soft Slate/Whitish palette with High-Contrast Typography
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@600;700;800&display=swap');

/* ══════════════════════════════════════
   BASE & THEME VARIABLES (Compatible with Light, Dark & System Modes)
══════════════════════════════════════ */
:root, [data-testid="stAppViewContainer"], [data-testid="stHeader"], .stApp, section[data-testid="stSidebar"] {
    --text-color: #111827 !important;
    --background-color: #f1f3fc !important;
    --secondary-background-color: #eef1f9 !important;
    --primary-color: #7c3aed !important;
}

html, body, .stApp {
    font-family: 'Inter', sans-serif;
    background: #f1f3fc !important;
    color: #111827 !important;
    margin: 0; padding: 0;
}
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #e8ebf8; }
::-webkit-scrollbar-thumb { background: #b8c0e6; border-radius: 10px; }
#MainMenu, footer, header { visibility: hidden; }

/* Global typography visibility across all 3 modes */
h1, h2, h3, h4, h5, h6 {
    color: #111827 !important;
}
p, span, li, label, [data-testid="stMarkdownContainer"] p {
    color: #1f2937 !important;
}

/* ══════════════════════════════════════
   GLOBAL BUTTONS FIX: Slightly Dark Whitish & Crisp High-Contrast Text
   (Prevents black unreadable buttons in Dark/System Mode)
══════════════════════════════════════ */
button,
button[kind="secondary"],
button[data-testid="baseButton-secondary"],
button[data-testid="stBaseButton-secondary"],
.stButton > button,
div[data-testid="stButton"] > button,
div[data-testid="stButton"] button,
section[data-testid="stSidebar"] button,
section[data-testid="stSidebar"] [data-testid="baseButton-secondary"],
[data-testid="stExpander"] button,
div[data-testid="column"] button,
div[data-testid="column"] [data-testid="baseButton-secondary"] {
    background-color: #eef1f9 !important;  /* Soft slightly dark whitish / soft slate */
    color: #111827 !important;             /* High-contrast crisp dark text */
    border: 1.5px solid #cfd5eb !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    font-size: 0.86rem !important;
    padding: 0.5rem 0.95rem !important;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.04) !important;
    transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
    opacity: 1 !important;
    visibility: visible !important;
}

/* Force inner text elements (<p>, <span>, containers) to always be completely visible */
button p,
button span,
button div,
button [data-testid="stMarkdownContainer"],
button [data-testid="stMarkdownContainer"] p,
div[data-testid="stButton"] button p,
div[data-testid="stButton"] button span,
div[data-testid="stButton"] button [data-testid="stMarkdownContainer"] p,
section[data-testid="stSidebar"] button p,
section[data-testid="stSidebar"] button span,
[data-testid="stExpander"] button p,
div[data-testid="column"] button p {
    color: #111827 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
    visibility: visible !important;
}

/* Hover state across all standard buttons */
button:hover,
button[kind="secondary"]:hover,
button[data-testid="baseButton-secondary"]:hover,
.stButton > button:hover,
div[data-testid="stButton"] > button:hover,
section[data-testid="stSidebar"] button:hover,
[data-testid="stExpander"] button:hover,
div[data-testid="column"] button:hover {
    background-color: #e0e5f8 !important;
    color: #6d28d9 !important;
    border-color: #8b5cf6 !important;
    box-shadow: 0 4px 14px rgba(109, 40, 217, 0.15) !important;
    transform: translateY(-1px) !important;
}

button:hover p,
button:hover span,
button:hover [data-testid="stMarkdownContainer"] p,
div[data-testid="stButton"] > button:hover p,
div[data-testid="stButton"] > button:hover span,
section[data-testid="stSidebar"] button:hover p {
    color: #6d28d9 !important;
}

button:active {
    transform: translateY(0px) !important;
}

/* ══════════════════════════════════════
   SPECIFIC BUTTON FIXES: Reset, See All & Recent Trips
══════════════════════════════════════ */
/* 1. Main Chat Input Reset Button */
.reset-btn-wrap button,
.reset-btn-wrap button p,
.reset-btn-wrap button span,
.reset-btn-wrap button [data-testid="stMarkdownContainer"] p {
    background-color: #fef2f2 !important;  /* Soft light rose-whitish */
    color: #b91c1c !important;             /* High contrast dark red text */
    border: 1.5px solid #fecaca !important;
    font-weight: 700 !important;
    opacity: 1 !important;
    visibility: visible !important;
}
.reset-btn-wrap button:hover,
.reset-btn-wrap button:hover p,
.reset-btn-wrap button:hover span {
    background-color: #fee2e2 !important;
    color: #991b1b !important;
    border-color: #f87171 !important;
    box-shadow: 0 4px 12px rgba(239, 68, 68, 0.18) !important;
}

/* 2. Sidebar Preferences Reset Session Button */
.reset-session-btn button,
.reset-session-btn button p,
.reset-session-btn button span,
.reset-session-btn button [data-testid="stMarkdownContainer"] p {
    background-color: #fef2f2 !important;
    color: #b91c1c !important;
    border: 1.5px solid #fecaca !important;
    font-weight: 700 !important;
    opacity: 1 !important;
    visibility: visible !important;
}
.reset-session-btn button:hover,
.reset-session-btn button:hover p,
.reset-session-btn button:hover span {
    background-color: #fee2e2 !important;
    color: #991b1b !important;
    border-color: #f87171 !important;
    box-shadow: 0 4px 12px rgba(239, 68, 68, 0.18) !important;
}

/* 3. See All Inspiration Button */
.see-all-btn button,
.see-all-btn button p,
.see-all-btn button span,
.see-all-btn button [data-testid="stMarkdownContainer"] p {
    background-color: #ede9fe !important;  /* Soft lilac-whitish */
    color: #6d28d9 !important;             /* Deep vibrant purple text */
    border: 1.5px solid #c4b5fd !important;
    font-size: 0.8rem !important;
    font-weight: 700 !important;
    padding: 0.3rem 0.75rem !important;
    border-radius: 10px !important;
    opacity: 1 !important;
    visibility: visible !important;
}
.see-all-btn button:hover,
.see-all-btn button:hover p,
.see-all-btn button:hover span {
    background-color: #ddd6fe !important;
    color: #5b21b6 !important;
    border-color: #8b5cf6 !important;
    box-shadow: 0 4px 12px rgba(109, 40, 217, 0.18) !important;
}

/* 4. Recent Trips Buttons in Sidebar */
.recent-trip-item button,
.recent-trip-item button p,
.recent-trip-item button span,
.recent-trip-item button [data-testid="stMarkdownContainer"] p {
    background-color: #f0f2fa !important;
    color: #111827 !important;
    border: 1.5px solid #d4daee !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
    text-align: left !important;
    opacity: 1 !important;
    visibility: visible !important;
}
.recent-trip-item button:hover,
.recent-trip-item button:hover p,
.recent-trip-item button:hover span {
    background-color: #e2e7f8 !important;
    color: #6d28d9 !important;
    border-color: #a78bfa !important;
}
.recent-trip-item.nav-active button,
.recent-trip-item.nav-active button p,
.recent-trip-item.nav-active button span {
    background-color: #ede9fe !important;
    color: #6d28d9 !important;
    border: 1.5px solid #a78bfa !important;
    font-weight: 700 !important;
}

/* Download Button Visibility Fix */
div[data-testid="stDownloadButton"] > button,
div[data-testid="stDownloadButton"] > button p,
div[data-testid="stDownloadButton"] > button span {
    background-color: #eef1f9 !important;
    color: #111827 !important;
    border: 1.5px solid #cfd5eb !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}
div[data-testid="stDownloadButton"] > button:hover,
div[data-testid="stDownloadButton"] > button:hover p {
    background-color: #e0e5f8 !important;
    color: #6d28d9 !important;
    border-color: #8b5cf6 !important;
}

/* ══════════════════════════════════════
   PRIMARY ACTION BUTTONS (Vibrant Purple Gradient)
══════════════════════════════════════ */
.gen-btn-wrap button,
.gen-btn-wrap button p,
.gen-btn-wrap button span,
.sb-new-chat-wrap button,
.sb-new-chat-wrap button p,
.sb-new-chat-wrap button span,
.primary-btn button,
.primary-btn button p,
.primary-btn button span {
    background: linear-gradient(135deg, #7c3aed 0%, #a855f7 100%) !important;
    color: #ffffff !important;
    border: none !important;
    font-weight: 700 !important;
    border-radius: 14px !important;
    box-shadow: 0 4px 18px rgba(124, 58, 237, 0.35) !important;
}
.gen-btn-wrap button p,
.gen-btn-wrap button span,
.sb-new-chat-wrap button p,
.sb-new-chat-wrap button span,
.primary-btn button p,
.primary-btn button span {
    color: #ffffff !important;
}
.gen-btn-wrap button:hover,
.sb-new-chat-wrap button:hover,
.primary-btn button:hover {
    background: linear-gradient(135deg, #6d28d9 0%, #9333ea 100%) !important;
    color: #ffffff !important;
    box-shadow: 0 6px 24px rgba(124, 58, 237, 0.5) !important;
    transform: translateY(-2px) !important;
}
.gen-btn-wrap button:hover p,
.sb-new-chat-wrap button:hover p {
    color: #ffffff !important;
}

/* Approval Actions */
.approve-btn button,
.approve-btn button p,
.approve-btn button span {
    background: linear-gradient(135deg, #059669 0%, #10b981 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 4px 14px rgba(16, 185, 129, 0.35) !important;
}
.approve-btn button:hover,
.approve-btn button:hover p {
    color: #ffffff !important;
}

.reject-btn button,
.reject-btn button p,
.reject-btn button span {
    background: linear-gradient(135deg, #dc2626 0%, #ef4444 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 4px 14px rgba(239, 68, 68, 0.35) !important;
}
.reject-btn button:hover,
.reject-btn button:hover p {
    color: #ffffff !important;
}

/* Sidebar Nav Buttons (Active vs Inactive) */
.nav-btn button,
.nav-btn button p,
.nav-btn button span {
    background-color: #f0f2fa !important;
    color: #111827 !important;
    border: 1.5px solid #d4daee !important;
    text-align: left !important;
}
.nav-active button,
.nav-active button p,
.nav-active button span {
    background-color: #ede9fe !important;
    color: #6d28d9 !important;
    border: 1.5px solid #c4b5fd !important;
    font-weight: 700 !important;
}

/* ══════════════════════════════════════
   SIDEBAR (Left Navigation)
══════════════════════════════════════ */
section[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 1.5px solid #e2e6f5 !important;
    min-width: 250px !important;
    max-width: 270px !important;
    padding: 0 !important;
}

.sb-logo {
    display: flex; align-items: center; gap: 10px;
    padding: 1.2rem 1.2rem 0.5rem;
    font-family: 'Poppins', sans-serif;
    font-size: 1.35rem; font-weight: 800; color: #1a1a2e;
}
.sb-logo-icon {
    width: 36px; height: 36px; border-radius: 10px;
    background: linear-gradient(135deg, #7c3aed, #a855f7);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.05rem; color: #fff;
    box-shadow: 0 4px 12px rgba(124, 58, 237, 0.3);
}

.sb-section-label {
    padding: 0.8rem 1.2rem 0.3rem;
    font-size: 0.68rem; font-weight: 800;
    letter-spacing: 0.12em; text-transform: uppercase;
    color: #8b92a5;
}

.sb-trending {
    margin: 0.6rem 0.8rem 0;
    border-radius: 16px; overflow: hidden;
    position: relative; height: 110px;
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
}
.sb-trending img {
    width: 100%; height: 100%;
    object-fit: cover; filter: brightness(0.7);
}
.sb-trending-label {
    position: absolute; bottom: 10px; left: 12px;
    color: #fff; font-size: 0.82rem; font-weight: 700;
}
.sb-trending-badge {
    position: absolute; top: 10px; right: 10px;
    background: rgba(124,58,237,0.9);
    color: #fff; font-size: 0.65rem; font-weight: 700;
    border-radius: 20px; padding: 2px 8px; letter-spacing: 0.08em;
}

/* ══════════════════════════════════════
   TOPBAR & HEADERS
══════════════════════════════════════ */
.topbar {
    display: flex; align-items: center;
    justify-content: space-between;
    margin-bottom: 1.4rem;
}
.topbar-title {
    font-family: 'Poppins', sans-serif;
    font-size: 1.4rem; font-weight: 800; color: #1a1a2e;
}
.topbar-tagline {
    font-size: 0.82rem; color: #6b7280; margin-top: -2px;
}
.topbar-search {
    display: flex; align-items: center;
    background: #ffffff; border: 1.5px solid #dcdff2;
    border-radius: 24px; padding: 0.45rem 1.1rem;
    gap: 0.5rem; min-width: 220px;
    font-size: 0.84rem; color: #8b92a5;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

/* ══════════════════════════════════════
   HERO BANNER & CHIPS
══════════════════════════════════════ */
.hero-centre {
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    padding: 2rem 1rem 1.2rem;
    text-align: center;
}
.hero-illustration {
    width: 140px; height: 120px;
    background: linear-gradient(135deg, #ede9fe 0%, #dbeafe 100%);
    border-radius: 50%; display: flex; align-items: center;
    justify-content: center; font-size: 4rem;
    box-shadow: 0 8px 30px rgba(124,58,237,0.12);
    margin-bottom: 0.4rem;
}
.hero-centre h1 {
    font-family: 'Poppins', sans-serif;
    font-size: 2.2rem; font-weight: 800;
    color: #1a1a2e; margin: 0.6rem 0 0.3rem;
}
.hero-centre p {
    color: #555d72; font-size: 0.95rem;
    max-width: 480px; line-height: 1.5; margin-bottom: 1.2rem;
}

/* ══════════════════════════════════════
   METRIC BOXES & CARDS
══════════════════════════════════════ */
.metrics-row { display: flex; gap: 0.8rem; margin: 1.2rem 0; }
.metric-box {
    flex: 1; background: #ffffff;
    border: 1.5px solid #dcdff2;
    border-radius: 16px; padding: 1rem 0.8rem;
    text-align: center;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    transition: transform 0.2s;
}
.metric-box:hover { transform: translateY(-2px); }
.metric-icon { font-size: 1.3rem; }
.metric-val { font-size: 1.5rem; font-weight: 800; color: #7c3aed; }
.metric-lbl { font-size: 0.7rem; color: #71788f; text-transform: uppercase; letter-spacing: 0.08em; margin-top: 2px; }

/* ══════════════════════════════════════
   BANNERS (Slightly Dark Whitish / Soft Cool Gray)
══════════════════════════════════════ */
.supervisor-banner {
    background: #eef1fa !important;  /* Soft slightly dark whitish */
    border: 1.5px solid #d0d6ee !important;
    border-left: 4.5px solid #7c3aed !important;
    border-radius: 14px;
    padding: 0.9rem 1.2rem;
    color: #241442 !important;
    font-size: 0.88rem; line-height: 1.6;
    margin-bottom: 1rem;
}
.save-bar {
    background: #eef1fa !important;
    border: 1.5px solid #d0d6ee !important;
    border-radius: 12px;
    padding: 0.65rem 1.1rem;
    color: #3b2875 !important;
    font-size: 0.85rem; margin-top: 0.5rem;
}
.stAlert {
    background: #eef1fa !important;
    border: 1.5px solid #d0d6ee !important;
    border-radius: 14px !important;
    color: #1a1a2e !important;
}

/* ══════════════════════════════════════
   RESULT TABS & CARDS
══════════════════════════════════════ */
.stTabs [data-baseweb="tab-list"] {
    background: #ffffff !important;
    border-radius: 14px !important;
    padding: 0.3rem !important;
    gap: 0.3rem !important;
    border: 1.5px solid #dcdff2 !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.03) !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border-radius: 10px !important;
    color: #555d72 !important;
    font-weight: 600 !important;
    padding: 0.45rem 1rem !important;
    border: none !important;
    font-size: 0.84rem !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #7c3aed, #a855f7) !important;
    color: #ffffff !important;
}
.stTabs [data-baseweb="tab-panel"] {
    background: #ffffff !important;
    border-radius: 0 0 16px 16px !important;
    border: 1.5px solid #dcdff2 !important;
    border-top: none !important;
    padding: 1.4rem !important;
    color: #2c3149 !important;
}

.result-card {
    background: #f8faff;
    border: 1.5px solid #e1e6f8;
    border-radius: 14px; padding: 1.3rem 1.5rem;
    color: #2c3149; font-size: 0.91rem; line-height: 1.8;
}

.final-card {
    background: linear-gradient(160deg, #ffffff 0%, #f6f3ff 100%);
    border: 1.5px solid #d3c7fb;
    border-left: 5px solid #7c3aed;
    border-radius: 18px;
    padding: 2rem 2.2rem;
    color: #1a1a2e; line-height: 1.9; font-size: 0.95rem;
    box-shadow: 0 8px 32px rgba(124,58,237,0.08);
}

.approval-card {
    background: #fffdf5;
    border: 1.5px solid #fde68a;
    border-left: 5px solid #f59e0b;
    border-radius: 18px; padding: 1.5rem 1.8rem;
    margin: 1.4rem 0;
    box-shadow: 0 4px 16px rgba(245,158,11,0.08);
}
.approval-title {
    font-size: 1.1rem; font-weight: 800; color: #92400e;
    display: flex; align-items: center; gap: 8px; margin-bottom: 0.3rem;
}
.approval-sub { color: #78350f; font-size: 0.86rem; margin-bottom: 1rem; }
.itinerary-preview {
    background: #ffffff; border: 1.5px solid #fde68a;
    border-radius: 12px; padding: 1.1rem 1.3rem;
    color: #2c3149; font-size: 0.88rem; line-height: 1.8;
    max-height: 380px; overflow-y: auto;
    margin-bottom: 1rem; white-space: pre-wrap;
}

/* ══════════════════════════════════════
   INPUTS & TEXTAREAS
══════════════════════════════════════ */
.stTextArea textarea {
    background: #ffffff !important;
    border: 1.5px solid #dcdff2 !important;
    border-radius: 14px !important;
    color: #1a1a2e !important; font-size: 0.95rem !important;
    resize: none !important; line-height: 1.6 !important;
}
.stTextArea textarea:focus {
    border-color: #a78bfa !important;
    box-shadow: 0 0 0 3px rgba(167,139,250,0.25) !important;
}
.stTextArea textarea::placeholder { color: #9ca3af !important; }

/* Discovery card styles */
.feature-card {
    background: #ffffff;
    border: 1.5px solid #dcdff2;
    border-radius: 16px;
    padding: 1.2rem;
    margin-bottom: 1rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.03);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.feature-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 18px rgba(0,0,0,0.06);
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# CONSTANTS & METADATA
# ─────────────────────────────────────────────────────────────────────────────

AGENT_META = {
    "supervisor":      ("🧭", "Supervisor Agent",    "Validating constraints & routing tasks"),
    "flight_agent":    ("✈️", "Flight Agent",         "Airports, routes, schedules & fares"),
    "hotel_agent":     ("🏨", "Hotel Agent",          "Accommodations & neighborhood curation"),
    "weather_agent":   ("🌤️", "Weather Agent",        "Live conditions & forecast assessment"),
    "budget_agent":    ("💰", "Budget Agent",         "Cost tiering, risk & savings analysis"),
    "itinerary_agent": ("🗓️", "Itinerary Agent",      "Structured chronological itinerary"),
    "human_approval":  ("👤", "Human Review",         "Awaiting traveler verification"),
    "final_response":  ("🎯", "Final Response Agent", "Polishing user-ready master plan"),
}

QUICK_PROMPTS = [
    ("🌸 7-Day Japan Blossom", "Plan a complete 7-day Japan trip from Delhi under ₹2 Lakhs for 2 adults, focusing on cherry blossoms, cultural sights in Tokyo and Kyoto, and bullet trains."),
    ("🗼 Paris Romantic 5-Day", "5-day romantic getaway to Paris for a couple with boutique hotels, Seine river cruise, culinary tasting, and Louvre highlights."),
    ("🏝️ Bali Backpacking 10-Day", "10-day budget backpacking trip across Bali (Ubud, Canggu, Nusa Penida) under $70/day including surf spots and scooter rentals."),
    ("🏙️ Dubai Weekend Luxury", "4-day family weekend in Dubai visiting Burj Khalifa, Desert Safari, Marina luxury hotels, and Dubai Mall with relaxed pacing."),
    ("🏔️ Swiss Alps Adventure", "6-day scenic train and hiking itinerary through Switzerland (Zurich, Lucerne, Interlaken, Zermatt) with Swiss Travel Pass tips."),
]

SMART_PICKS = [
    ("🇯🇵 Tokyo",  "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=400&q=75", "Urban & Culture", "Plan a 5-day cultural trip to Tokyo covering Shibuya, Asakusa temples, and culinary streets."),
    ("🇬🇧 London", "https://images.unsplash.com/photo-1513635269975-59663e0ac1ad?w=400&q=75", "History & Parks", "Plan a 4-day historic exploration of London including museums, West End, and iconic landmarks."),
    ("🏔️ Alps",    "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&q=75", "Nature & Serenity", "Plan a 6-day hiking and mountain train journey in the Swiss Alps under mid-range budget."),
]

INSPIRE_PICKS = [
    ("🤿 Maldives Marine Safari", "https://images.unsplash.com/photo-1573843981267-be1ceea393e8?w=400&q=75", "Plan a 5-day island resort stay in Maldives with scuba diving, water villa, and coral reef tours."),
    ("🏄 Costa Rica Adventure",   "https://images.unsplash.com/photo-1530870110042-98b2cb110834?w=400&q=75", "Plan a 7-day Costa Rica adventure with rainforest canopy ziplining, surfing in Tamarindo, and volcano hot springs."),
]

DESTINATION_CATALOG = [
    {
        "city": "Tokyo, Japan",
        "tag": "Culture & Tech",
        "budget": "$120 - $220 / day",
        "season": "March – May & Oct – Nov",
        "img": "https://images.unsplash.com/photo-1503899036084-c55cdd92da26?w=500&q=75",
        "prompt": "Plan a 7-day trip to Tokyo exploring vibrant tech in Akihabara, Senso-ji temple in Asakusa, Shibuya Crossing, and culinary day trip to Hakone."
    },
    {
        "city": "Rome, Italy",
        "tag": "Ancient History & Cuisine",
        "budget": "€90 - €180 / day",
        "season": "April – June & Sept – Oct",
        "img": "https://images.unsplash.com/photo-1552832230-c0197dd311b5?w=500&q=75",
        "prompt": "Plan a 5-day walking and dining itinerary in Rome covering the Colosseum, Vatican Museums, Trastevere dining, and Trevi Fountain."
    },
    {
        "city": "Bangkok, Thailand",
        "tag": "Night Markets & Temples",
        "budget": "$40 - $90 / day",
        "season": "November – February",
        "img": "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=500&q=75",
        "prompt": "Plan a vibrant 4-day Bangkok itinerary covering Grand Palace, Chao Phraya river express, Chatuchak weekend market, and rooftop dining."
    },
    {
        "city": "Reykjavik, Iceland",
        "tag": "Glaciers & Northern Lights",
        "budget": "$150 - $280 / day",
        "season": "Sept – March (Aurora) / June – Aug (Midnight Sun)",
        "img": "https://images.unsplash.com/photo-1504893524553-b855bce32c67?w=500&q=75",
        "prompt": "Plan a 6-day Iceland Ring Road / Golden Circle expedition visiting Gullfoss waterfall, Geysir, black sand beaches of Vik, and Blue Lagoon."
    },
    {
        "city": "Dubai, UAE",
        "tag": "Modern Luxury & Desert",
        "budget": "$130 - $300 / day",
        "season": "November – March",
        "img": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=500&q=75",
        "prompt": "Plan a 4-day trip to Dubai with desert safari dune bashing, Burj Khalifa observation deck, Dubai Marina yacht tour, and traditional souks."
    },
    {
        "city": "Cusco & Machu Picchu, Peru",
        "tag": "Inca Wonders & Treks",
        "budget": "$60 - $130 / day",
        "season": "May – October (Dry season)",
        "img": "https://images.unsplash.com/photo-1526392060635-9d6019884377?w=500&q=75",
        "prompt": "Plan a 7-day Peru adventure with 2 days acclimatizing in Cusco, Sacred Valley exploration, and scenic train + day hike to Machu Picchu."
    }
]

# ─────────────────────────────────────────────────────────────────────────────
# HELPER FUNCTIONS & STATE MANAGEMENT
# ─────────────────────────────────────────────────────────────────────────────

def make_conversation_name(query: str) -> str:
    """Generate a concise, human-readable trip name from the user's query."""
    q = query.strip()
    if not q:
        return "New Trip"
    words = q.split()
    stop_words = {"a","an","the","to","from","for","in","on","at","and","or","with","i","me","my","us","we","want","plan","trip","travel","visit","please"}
    meaningful = [w.capitalize() for w in words if w.lower() not in stop_words][:5]
    name = " ".join(meaningful) if meaningful else " ".join(words[:4]).title()
    return name if len(name) <= 30 else name[:28] + "…"


def init_session():
    """Ensure all required session state variables exist with safe defaults."""
    if "thread_id" not in st.session_state:
        st.session_state.thread_id = str(uuid.uuid4())
    defaults = {
        "current_nav":           "Chats",       # Active navigation tab: Chats, Trips, Explore, Saved, Inspiration, Community
        "conv_name":             "New Trip",
        "active_query":          "",
        "draft_itinerary":       "",
        "approval_request":      "",
        "waiting_for_approval":  False,
        "collected":             {},
        "run_complete":          False,
        "final_plan":            "",
        "supervisor_reasoning":  "",
        "selected_agents":       [],
        "agent_logs":            {},
        "metrics":               {"agents_run": 0, "llm_calls": 0, "status": "Ready"},
        "trip_history":          [],            # List of stored trips in session
        "auto_approve":          False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_session()


def new_thread(initial_query: str = ""):
    """Initialize a brand-new conversation thread with clean state."""
    st.session_state.thread_id            = str(uuid.uuid4())
    st.session_state.conv_name            = make_conversation_name(initial_query) if initial_query else "New Trip"
    st.session_state.active_query         = initial_query
    st.session_state.waiting_for_approval = False
    st.session_state.draft_itinerary      = ""
    st.session_state.approval_request     = ""
    st.session_state.collected            = {}
    st.session_state.run_complete         = False
    st.session_state.final_plan           = ""
    st.session_state.supervisor_reasoning = ""
    st.session_state.selected_agents      = []
    st.session_state.agent_logs           = {}
    st.session_state.metrics              = {"agents_run": 0, "llm_calls": 0, "status": "Ready"}
    st.session_state.current_nav          = "Chats"


def save_plan(query: str, content: str) -> str:
    """Persist generated travel plans as markdown files."""
    ts  = datetime.now().strftime("%Y%m%d_%H%M%S")
    fn  = f"travel_plan_{ts}.md"
    d   = os.path.join(os.path.dirname(__file__), "travel_plans")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, fn), "w", encoding="utf-8") as f:
        f.write(content)
    return fn


def build_export(query: str, c: dict) -> str:
    """Generate complete downloadable markdown report."""
    return f"""# ✈️ Voyager AI — Master Travel Plan
**Trip Title:** {c.get('conv_name', query)}
**User Query:** {query}
**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Thread ID:** {st.session_state.thread_id}

---

## 🧭 Supervisor Orchestration
{c.get("supervisor_reasoning", "N/A")}

---

## ✈️ Flight Logistics
{c.get("flight_results", "N/A")}

---

## 🏨 Curated Accommodations
{c.get("hotel_results", "N/A")}

---

## 🌤️ Local Weather & Seasonality
{c.get("weather_results", "N/A")}

---

## 💰 Budget & Cost Assessment
{c.get("budget_results", "N/A")}

---

## 🗓️ Detailed Chronological Itinerary
{c.get("itinerary", "N/A")}

---

## 🎯 Polished Final Plan
{c.get("final_response", "N/A")}

---
*Generated by Voyager AI Autonomous Multi-Agent Engine (Groq LLaMA 3.3 70B · LangGraph · Model Context Protocol)*
"""


def load_past_saved_plans():
    """Load previously saved travel plans from the travel_plans directory."""
    d = os.path.join(os.path.dirname(__file__), "travel_plans")
    if not os.path.exists(d):
        return []
    files = glob.glob(os.path.join(d, "travel_plan_*.md"))
    files.sort(key=os.path.getmtime, reverse=True)
    loaded = []
    for f in files[:10]:
        try:
            with open(f, "r", encoding="utf-8") as fp:
                lines = fp.readlines()
                title = os.path.basename(f)
                query_snippet = "Saved Trip Plan"
                for line in lines[:10]:
                    if line.startswith("**Trip Title:**") or line.startswith("**Query:**"):
                        query_snippet = line.split(":", 1)[1].strip()
                        break
                loaded.append({"file": f, "filename": os.path.basename(f), "title": query_snippet, "date": datetime.fromtimestamp(os.path.getmtime(f)).strftime("%d %b %Y, %H:%M")})
        except Exception:
            continue
    return loaded


# ─────────────────────────────────────────────────────────────────────────────
# 3-COLUMN MASTER LAYOUT
# ─────────────────────────────────────────────────────────────────────────────

left_col, centre_col, right_col = st.columns([1.15, 3.35, 1.85])


# ══════════════════════════════════════════════════════════════════════════════
# LEFT COLUMN: SIDEBAR NAVIGATION & HISTORY
# ══════════════════════════════════════════════════════════════════════════════

with left_col:

    # Logo Header
    st.markdown("""
    <div class="sb-logo">
        <div class="sb-logo-icon">✈</div>
        Voyager AI
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height: 4px;'></div>", unsafe_allow_html=True)

    # Primary "New Chat" Trigger
    st.markdown('<div class="sb-new-chat-wrap">', unsafe_allow_html=True)
    if st.button("＋  New Trip Chat", key="btn_sb_new_chat", use_container_width=True):
        new_thread()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<hr style='margin: 0.6rem 0.5rem;'>", unsafe_allow_html=True)

    # Interactive Navigation Menu (All buttons now functional!)
    nav_tabs = [
        ("💬", "Chats"),
        ("🛫", "Trips"),
        ("🗺️", "Explore"),
        ("🔖", "Saved"),
        ("💡", "Inspiration"),
        ("👥", "Community"),
    ]

    st.markdown('<div class="sb-section-label">Navigation</div>', unsafe_allow_html=True)

    for icon, label in nav_tabs:
        is_active = (st.session_state.current_nav == label)
        container_cls = "nav-active" if is_active else "nav-btn"
        st.markdown(f'<div class="{container_cls}">', unsafe_allow_html=True)
        btn_label = f"{icon}  {label}"
        if label == "Trips" and len(st.session_state.trip_history) > 0:
            btn_label += f" ({len(st.session_state.trip_history)})"

        if st.button(btn_label, key=f"nav_btn_{label}", use_container_width=True):
            st.session_state.current_nav = label
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<hr style='margin: 0.6rem 0.5rem;'>", unsafe_allow_html=True)

    # Active Conversation History
    if st.session_state.trip_history:
        st.markdown('<div class="sb-section-label">Recent Trips</div>', unsafe_allow_html=True)
        for i, item in enumerate(reversed(st.session_state.trip_history[-6:])):
            is_selected = (item["thread"] == st.session_state.thread_id)
            hist_style = "nav-active" if is_selected else "nav-btn"
            st.markdown(f'<div class="{hist_style} recent-trip-item">', unsafe_allow_html=True)
            if st.button(f"📍 {item['name'][:18]}", key=f"hist_trip_{i}", use_container_width=True, help=item['query']):
                st.session_state.thread_id = item["thread"]
                st.session_state.conv_name = item["name"]
                st.session_state.active_query = item["query"]
                st.session_state.final_plan = item.get("final_full", item.get("final", ""))
                st.session_state.collected["final_response"] = st.session_state.final_plan
                st.session_state.run_complete = True
                st.session_state.current_nav = "Chats"
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

    # Trending Destination Card with Interactive One-Click Plan Button
    st.markdown('<div class="sb-section-label">Trending Destination</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="sb-trending">
        <img src="https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=400&q=75" alt="Bangkok"/>
        <div class="sb-trending-label">🇹🇭 Bangkok, Thailand</div>
        <div class="sb-trending-badge">TRENDING</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div style="padding: 0.35rem 0.8rem;">', unsafe_allow_html=True)
    if st.button("✈️ Plan Trip to Bangkok", key="btn_quick_bangkok", use_container_width=True):
        new_thread("Plan a vibrant 5-day cultural and street food trip to Bangkok with night markets, Grand Palace, and luxury riverside hotel.")
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # Settings & Reset Options
    with st.expander("⚙️ Preferences & Settings", expanded=False):
        st.session_state.auto_approve = st.toggle(
            "Auto-approve itinerary",
            value=st.session_state.auto_approve,
            help="When enabled, bypasses the human-in-the-loop review step for fully automated runs."
        )
        st.caption("Auto-approval streamlines instant plan generation without pausing.")
        st.markdown('<div class="reset-session-btn">', unsafe_allow_html=True)
        if st.button("🔄 Reset Current Session", key="btn_reset_full", use_container_width=True):
            st.session_state.clear()
            init_session()
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # Session Status Footer
    st.markdown(f"""
    <div style="padding: 0.8rem 1.1rem; font-size: 0.72rem; color: #8b92a5;">
        Session: <code>{st.session_state.thread_id[:8]}…</code><br>
        Engine: <b>LangGraph Multi-Agent</b>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# CENTRE COLUMN: DYNAMIC VIEWS BASED ON NAVIGATION
# ══════════════════════════════════════════════════════════════════════════════

with centre_col:

    # Topbar Display
    top_l, top_r = st.columns([2.5, 1.2])
    with top_l:
        st.markdown(f"""
        <div class="topbar-title">{st.session_state.conv_name}</div>
        <div class="topbar-tagline">View: <b>{st.session_state.current_nav}</b> · Voyager Autonomous Engine</div>
        """, unsafe_allow_html=True)
    with top_r:
        st.markdown("""
        <div class="topbar-search">
            🔍&nbsp; Search Trips, Stays, Flights…
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr style='margin: 0.5rem 0 1.2rem 0;'>", unsafe_allow_html=True)

    # ─────────────────────────────────────────────────────────────────────────
    # VIEW 1: TRIPS DASHBOARD (When user clicks 'Trips')
    # ─────────────────────────────────────────────────────────────────────────
    if st.session_state.current_nav == "Trips":

        st.markdown("### 🛫 Your Planned & Saved Trips")
        st.caption("All multi-agent travel plans generated during this session or saved on disk.")

        saved_disk_plans = load_past_saved_plans()
        total_count = len(st.session_state.trip_history) + len(saved_disk_plans)

        # Quick KPI Banner
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-icon">📂</div>
                <div class="metric-val">{total_count}</div>
                <div class="metric-lbl">Total Plans Created</div>
            </div>
            """, unsafe_allow_html=True)
        with c2:
            st.markdown("""
            <div class="metric-box">
                <div class="metric-icon">🌍</div>
                <div class="metric-val">100%</div>
                <div class="metric-lbl">Agent Verification</div>
            </div>
            """, unsafe_allow_html=True)
        with c3:
            st.markdown("""
            <div class="metric-box">
                <div class="metric-icon">⚡</div>
                <div class="metric-val">Active</div>
                <div class="metric-lbl">Multi-Agent Engine</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        if not st.session_state.trip_history and not saved_disk_plans:
            st.info("💡 You have not generated any trips yet. Use the **Chats** tab to build your first AI itinerary!")
            if st.button("🚀 Start Planning Now", key="btn_goto_chat_empty"):
                st.session_state.current_nav = "Chats"
                st.rerun()
        else:
            # Display session trips
            if st.session_state.trip_history:
                st.markdown("#### 🌟 Trips From Current Session")
                for idx, t in enumerate(reversed(st.session_state.trip_history)):
                    with st.container():
                        st.markdown(f"""
                        <div class="feature-card">
                            <div style="display:flex; justify-content:space-between; align-items:center;">
                                <h4 style="margin:0; color:#1a1a2e;">✈️ {t['name']}</h4>
                                <span style="font-size:0.75rem; color:#8b92a5;">{t['date']}</span>
                            </div>
                            <p style="margin: 0.4rem 0 0.8rem 0; font-size:0.86rem; color:#4b5563;"><b>Query:</b> {t['query']}</p>
                            <div style="font-size:0.84rem; color:#6b7280; max-height:80px; overflow:hidden; text-overflow:ellipsis; margin-bottom:0.8rem;">
                                {t.get('final', '')[:180]}…
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                        btn_col1, btn_col2 = st.columns([1, 4])
                        with btn_col1:
                            if st.button(f"📖 Open Plan", key=f"btn_open_trip_{idx}"):
                                st.session_state.conv_name = t['name']
                                st.session_state.active_query = t['query']
                                st.session_state.thread_id = t['thread']
                                st.session_state.final_plan = t.get('final_full', t.get('final', ''))
                                st.session_state.collected['final_response'] = st.session_state.final_plan
                                st.session_state.run_complete = True
                                st.session_state.current_nav = "Chats"
                                st.rerun()

            # Display disk saved plans
            if saved_disk_plans:
                st.markdown("#### 📁 Plans Stored in `travel_plans/`")
                for s_idx, sp in enumerate(saved_disk_plans):
                    with st.container():
                        st.markdown(f"""
                        <div class="feature-card">
                            <div style="display:flex; justify-content:space-between; align-items:center;">
                                <span style="font-weight:700; color:#1a1a2e;">📄 {sp['filename']}</span>
                                <span style="font-size:0.75rem; color:#8b92a5;">{sp['date']}</span>
                            </div>
                            <div style="font-size:0.84rem; color:#4b5563; margin-top:0.3rem;">{sp['title']}</div>
                        </div>
                        """, unsafe_allow_html=True)

    # ─────────────────────────────────────────────────────────────────────────
    # VIEW 2: DESTINATION EXPLORER (When user clicks 'Explore')
    # ─────────────────────────────────────────────────────────────────────────
    elif st.session_state.current_nav == "Explore":

        st.markdown("### 🗺️ Global Destination Intelligence")
        st.caption("Curated destinations paired with live pricing insights and 1-click autonomous itinerary generation.")

        # Destination Grid
        exp_cols = st.columns(2)
        for i, dest in enumerate(DESTINATION_CATALOG):
            with exp_cols[i % 2]:
                st.markdown(f"""
                <div class="feature-card">
                    <img src="{dest['img']}" style="width:100%; height:170px; object-fit:cover; border-radius:12px; margin-bottom:0.8rem;"/>
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.4rem;">
                        <h4 style="margin:0; font-size:1.1rem; color:#1a1a2e;">{dest['city']}</h4>
                        <span style="background:#ede9fe; color:#7c3aed; font-size:0.7rem; font-weight:700; padding:2px 8px; border-radius:20px;">
                            {dest['tag']}
                        </span>
                    </div>
                    <div style="font-size:0.82rem; color:#4b5563; margin-bottom:0.3rem;">
                        💰 <b>Est. Budget:</b> {dest['budget']}
                    </div>
                    <div style="font-size:0.82rem; color:#4b5563; margin-bottom:0.8rem;">
                        🗓️ <b>Best Season:</b> {dest['season']}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if st.button(f"✈️ Plan Trip to {dest['city'].split(',')[0]}", key=f"btn_explore_plan_{i}", use_container_width=True):
                    new_thread(dest['prompt'])
                    st.rerun()

    # ─────────────────────────────────────────────────────────────────────────
    # VIEW 3: SAVED & BOOKMARKS (When user clicks 'Saved')
    # ─────────────────────────────────────────────────────────────────────────
    elif st.session_state.current_nav == "Saved":

        st.markdown("### 🔖 Saved Collections & Travel Checklist")
        st.caption("Essential pre-departure tools, visa essentials, and your bookmarked itineraries.")

        col_s1, col_s2 = st.columns([1.5, 1])

        with col_s1:
            st.markdown("#### 🎒 Universal Pre-Departure Checklist")
            st.markdown("""
            Ensure your prerequisites are complete before dispatching flight and hotel bookings:
            """)
            st.checkbox("Passport validity verified (Minimum 6 months from travel date)", value=True)
            st.checkbox("Tourist Visa or eVisa application submitted & approved")
            st.checkbox("International roaming or local eSIM (Airalo / Holafly) reserved")
            st.checkbox("Multi-currency zero forex debit/credit card activated (Niyo / Revolut)")
            st.checkbox("Comprehensive travel insurance policy secured with flight delay cover")
            st.checkbox("Offline Google Maps downloaded for destination city")

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("#### 📑 Quick Itinerary Bookmarks")
            if st.session_state.final_plan:
                st.success("✅ Current Active Plan is ready for export!")
                st.download_button(
                    "⬇️ Download Current Active Plan (.md)",
                    data=st.session_state.final_plan,
                    file_name="voyager_saved_plan.md",
                    mime="text/markdown",
                    use_container_width=True
                )
            else:
                st.info("No active plan in current buffer. Generate an itinerary in **Chats** to save it here.")

        with col_s2:
            st.markdown("""
            <div class="feature-card" style="background: linear-gradient(135deg, #ede9fe 0%, #f5f3ff 100%); border-color:#c4b5fd;">
                <h4 style="color:#6d28d9; margin-top:0;">💡 Voyager Pro Tip</h4>
                <p style="font-size:0.85rem; color:#4c1d95; line-height:1.6;">
                    Always store digital copies of your passport, visa confirmation, and hotel vouchers in an encrypted cloud drive accessible offline.
                </p>
            </div>
            """, unsafe_allow_html=True)

    # ─────────────────────────────────────────────────────────────────────────
    # VIEW 4: INSPIRATION (When user clicks 'Inspiration')
    # ─────────────────────────────────────────────────────────────────────────
    elif st.session_state.current_nav == "Inspiration":

        st.markdown("### 💡 Curated Itinerary Templates & Ideas")
        st.caption("Kickstart your next journey with curated itineraries built by seasoned travel strategists.")

        for p_idx, (title, prompt_text) in enumerate(QUICK_PROMPTS):
            with st.container():
                st.markdown(f"""
                <div class="feature-card">
                    <h4 style="margin:0 0 0.4rem 0; color:#1a1a2e;">{title}</h4>
                    <p style="font-size:0.88rem; color:#4b5563; line-height:1.6; margin-bottom:0.8rem;">
                        {prompt_text}
                    </p>
                </div>
                """, unsafe_allow_html=True)

                if st.button(f"🚀 Adopt This Itinerary Template", key=f"btn_adopt_prompt_{p_idx}", use_container_width=True):
                    new_thread(prompt_text)
                    st.rerun()

    # ─────────────────────────────────────────────────────────────────────────
    # VIEW 5: COMMUNITY & TRAVEL GUIDES (When user clicks 'Community')
    # ─────────────────────────────────────────────────────────────────────────
    elif st.session_state.current_nav == "Community":

        st.markdown("### 👥 Voyager Traveler Community & Intelligence")
        st.caption("Crowdsourced insights, visa rules, and hacks from global travelers.")

        comm_col1, comm_col2 = st.columns(2)

        with comm_col1:
            st.markdown("""
            <div class="feature-card">
                <h4>🛂 Visa Intelligence 2026</h4>
                <p style="font-size:0.85rem; color:#4b5563; line-height:1.6;">
                    • <b>Japan:</b> eVisa available for multiple nationalities; average turnaround 5 business days.<br>
                    • <b>Schengen:</b> Apply at least 45 days in advance during peak season.<br>
                    • <b>Thailand:</b> Visa-on-arrival / visa-exempt available for 60+ countries.
                </p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("✈️ Plan a Visa-Friendly Trip", key="btn_comm_visa"):
                new_thread("Plan a 7-day vacation to a visa-on-arrival or visa-free destination for Indian passport holders with tropical beaches and rich cuisine.")
                st.rerun()

        with comm_col2:
            st.markdown("""
            <div class="feature-card">
                <h4>💳 Cashless & Forex Essentials</h4>
                <p style="font-size:0.85rem; color:#4b5563; line-height:1.6;">
                    • Avoid airport currency conversion counters (high spreads).<br>
                    • Always choose billing in local currency at POS terminals to skip Dynamic Currency Conversion (DCC).<br>
                    • Carry at least $100 equivalent in local cash for small transit kiosks and street stalls.
                </p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("💰 Plan a Budget-Optimized Trip", key="btn_comm_budget"):
                new_thread("Plan a 6-day Southeast Asia trip strictly optimizing for low local transport and street food costs under $400 total.")
                st.rerun()

    # ─────────────────────────────────────────────────────────────────────────
    # VIEW 6 (DEFAULT): CHATS — CORE MULTI-AGENT INTERACTION
    # ─────────────────────────────────────────────────────────────────────────
    elif st.session_state.current_nav == "Chats":

        has_results = any(
            st.session_state.collected.get(k)
            for k in ["flight_results", "hotel_results", "weather_results",
                      "budget_results", "itinerary", "final_response"]
        )

        # ── LANDING STATE (No results yet) ───────────────────────────────────
        if not has_results and not st.session_state.waiting_for_approval:

            st.markdown("""
            <div class="hero-centre">
                <div class="hero-illustration">🏖️</div>
                <h1>Where to next?</h1>
                <p>Describe your dream vacation and watch our 7 specialized AI agents orchestrate flights, hotels, weather, and budget into a master plan.</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div style="text-align:center; font-size:0.75rem; font-weight:700; letter-spacing:0.1em; color:#8b92a5; margin-bottom:0.6rem; text-transform:uppercase;">Quick Start Itineraries</div>', unsafe_allow_html=True)

            # Responsive quick chips
            chip_col1, chip_col2, chip_col3 = st.columns(3)
            with chip_col1:
                if st.button("🌸 Japan 7-Day Cherry Blossom", key="chip_japan", use_container_width=True):
                    st.session_state.active_query = "Plan a complete 7-day Japan trip from Delhi under ₹2 Lakhs for 2 adults, focusing on cherry blossoms, cultural sights in Tokyo and Kyoto, and bullet trains."
                    st.rerun()
            with chip_col2:
                if st.button("🗼 Paris 5-Day Romance", key="chip_paris", use_container_width=True):
                    st.session_state.active_query = "5-day romantic getaway to Paris for a couple with boutique hotels, Seine river cruise, culinary tasting, and Louvre highlights."
                    st.rerun()
            with chip_col3:
                if st.button("🏝️ Bali 10-Day Backpacking", key="chip_bali", use_container_width=True):
                    st.session_state.active_query = "10-day budget backpacking trip across Bali (Ubud, Canggu, Nusa Penida) under $70/day including surf spots and scooter rentals."
                    st.rerun()

        # ── RESULT / ACTIVE STREAMING STATE ──────────────────────────────────
        else:
            c = st.session_state.collected

            if has_results:
                m = st.session_state.metrics
                st.markdown(f"""
                <div class="metrics-row">
                    <div class="metric-box">
                        <div class="metric-icon">🤖</div>
                        <div class="metric-val">{m["agents_run"]}</div>
                        <div class="metric-lbl">Agents Executed</div>
                    </div>
                    <div class="metric-box">
                        <div class="metric-icon">🔁</div>
                        <div class="metric-val">{m["llm_calls"]}</div>
                        <div class="metric-lbl">LLM Cycles</div>
                    </div>
                    <div class="metric-box">
                        <div class="metric-icon">📊</div>
                        <div class="metric-val" style="font-size:1.1rem; padding-top:0.35rem;">{m["status"]}</div>
                        <div class="metric-lbl">Graph Status</div>
                    </div>
                    <div class="metric-box">
                        <div class="metric-icon">🧵</div>
                        <div class="metric-val" style="font-size:0.95rem; padding-top:0.4rem;">{st.session_state.thread_id[:8]}…</div>
                        <div class="metric-lbl">Memory Thread</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if c.get("supervisor_reasoning"):
                    st.markdown(f"""
                    <div class="supervisor-banner">
                        🧭 <b>Supervisor Routing Reasoning:</b><br>{c["supervisor_reasoning"]}
                    </div>
                    """, unsafe_allow_html=True)

                # Tabbed outputs for individual agent specialties
                tab_labels, tab_keys = [], []
                for key, lbl in [("flight_results", "✈️ Flights"), ("hotel_results", "🏨 Accommodations"),
                                 ("weather_results", "🌤️ Weather"), ("budget_results", "💰 Cost & Budget"),
                                 ("itinerary", "🗓️ Draft Itinerary")]:
                    if c.get(key):
                        tab_labels.append(lbl)
                        tab_keys.append(key)

                if tab_labels:
                    st.markdown("##### 📋 Specialized Agent Intelligence")
                    tabs = st.tabs(tab_labels)
                    for tab, key in zip(tabs, tab_keys):
                        with tab:
                            st.markdown(f'<div class="result-card">{c[key]}</div>', unsafe_allow_html=True)

            # ── HUMAN-IN-THE-LOOP APPROVAL CARD ──────────────────────────────
            if st.session_state.waiting_for_approval:
                st.markdown("""
                <div class="approval-card">
                    <div class="approval-title">👤 Traveler Verification Required</div>
                    <div class="approval-sub">
                        The Itinerary Agent has produced a draft travel schedule. Please review it carefully. You can approve it immediately or submit custom feedback for revisions.
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if st.session_state.draft_itinerary:
                    with st.expander("📋 Review Draft Schedule", expanded=True):
                        st.markdown(
                            f'<div class="itinerary-preview">{st.session_state.draft_itinerary}</div>',
                            unsafe_allow_html=True,
                        )

                if st.session_state.auto_approve:
                    feedback_text = "Auto-approved by user preferences."
                    approve_action = True
                else:
                    feedback_text = st.text_area(
                        "✍️ Optional Modification Request (Leave blank to approve as-is)",
                        placeholder="e.g. Please swap Day 3 to include more shopping, and recommend more budget-friendly hotels in central areas.",
                        height=90,
                        key="feedback_user_input",
                    )
                    col_app, col_rej = st.columns(2)
                    approve_action = None
                    with col_app:
                        st.markdown('<div class="approve-btn">', unsafe_allow_html=True)
                        if st.button("✅  Approve Itinerary — Generate Master Plan", key="btn_confirm_approve", use_container_width=True):
                            approve_action = True
                        st.markdown('</div>', unsafe_allow_html=True)
                    with col_rej:
                        st.markdown('<div class="reject-btn">', unsafe_allow_html=True)
                        if st.button("🔄  Request Revision With Notes", key="btn_confirm_reject", use_container_width=True):
                            approve_action = False
                        st.markdown('</div>', unsafe_allow_html=True)

                if approve_action is not None:
                    config = {"configurable": {"thread_id": st.session_state.thread_id}}
                    feedback_payload = {
                        "approved": approve_action,
                        "feedback": feedback_text.strip() if feedback_text else ("Approved." if approve_action else "Please revise."),
                    }
                    st.session_state.waiting_for_approval = False
                    st.session_state.metrics["status"] = "Polishing Plan…"

                    with st.spinner("Finalizing polished travel plan with human feedback…"):
                        try:
                            for chunk in app.stream(Command(resume=feedback_payload), config=config, stream_mode="updates"):
                                for node_name, state_update in chunk.items():
                                    if node_name == "final_response":
                                        text = state_update.get("final_response", "")
                                        st.session_state.final_plan = text
                                        st.session_state.collected["final_response"] = text
                                    lc = state_update.get("llm_calls", 0)
                                    if lc:
                                        st.session_state.metrics["llm_calls"] = lc
                                        st.session_state.collected["llm_calls"] = lc
                        except Exception as exc:
                            st.error(f"⚠️ Error executing final response: {exc}")

                    st.session_state.run_complete = True
                    st.session_state.metrics["status"] = "✅ Complete"
                    st.session_state.trip_history.append({
                        "name": st.session_state.conv_name,
                        "query": st.session_state.active_query,
                        "date": datetime.now().strftime("%d %b %Y, %H:%M"),
                        "thread": st.session_state.thread_id,
                        "final": st.session_state.final_plan[:160],
                        "final_full": st.session_state.final_plan,
                    })
                    st.rerun()

            # ── FINAL POLISHED PLAN CARD ─────────────────────────────────────
            if st.session_state.run_complete and c.get("final_response"):
                st.markdown("<hr style='margin:1.4rem 0;'>", unsafe_allow_html=True)
                st.markdown("### 🎯 Master Travel Plan")
                st.markdown(f'<div class="final-card">{c["final_response"]}</div>', unsafe_allow_html=True)

                q = st.session_state.active_query
                export_md = build_export(q, c)
                fname = f"travel_plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
                saved_filename = save_plan(q, export_md)

                st.markdown("<br>", unsafe_allow_html=True)
                col_d1, col_d2, col_d3 = st.columns([1.5, 2.5, 1])
                with col_d1:
                    st.download_button(
                        "⬇️ Download Markdown Plan",
                        data=export_md,
                        file_name=fname,
                        mime="text/markdown",
                        use_container_width=True,
                    )
                with col_d2:
                    st.markdown(f'<div class="save-bar">📁 Auto-Saved to: <code>travel_plans/{saved_filename}</code></div>', unsafe_allow_html=True)
                with col_d3:
                    if st.button("＋ Plan Another", key="btn_plan_another_after_finish", use_container_width=True):
                        new_thread()
                        st.rerun()

        # ── STICKY QUERY INPUT & EXECUTION BAR ───────────────────────────────
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<hr style='margin: 0.8rem 0;'>", unsafe_allow_html=True)

        user_query_input = st.text_area(
            "Trip Prompt",
            value=st.session_state.active_query,
            placeholder="✈️  e.g. Plan a 7-day Japan trip from Delhi under ₹2 Lakhs with Tokyo, Kyoto, Mount Fuji and bullet trains…",
            height=95,
            label_visibility="collapsed",
            key="text_area_main_query",
        )

        col_run, col_clear = st.columns([6, 1])
        with col_run:
            st.markdown('<div class="gen-btn-wrap">', unsafe_allow_html=True)
            run_btn = st.button("🚀  Generate Autonomous Travel Plan", key="btn_run_generation", use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        with col_clear:
            st.markdown('<div class="reset-btn-wrap">', unsafe_allow_html=True)
            if st.button("🗑️ Reset", key="btn_clear_input", help="Clear current input"):
                st.session_state.active_query = ""
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div style="text-align:center; font-size:0.72rem; color:#8b92a5; margin-top:0.4rem;">Autonomous Multi-Agent Travel Engine. Real-time verification advised for critical visa & ticketing operations.</div>', unsafe_allow_html=True)

        # ── EXECUTION PIPELINE ───────────────────────────────────────────────
        if run_btn:
            if not user_query_input.strip():
                st.warning("⚠️ Please provide travel details or pick an inspiration prompt above.")
            else:
                conv_title = make_conversation_name(user_query_input)
                st.session_state.conv_name            = conv_title
                st.session_state.active_query         = user_query_input
                st.session_state.collected            = {}
                st.session_state.run_complete         = False
                st.session_state.final_plan           = ""
                st.session_state.waiting_for_approval = False
                st.session_state.supervisor_reasoning = ""
                st.session_state.selected_agents      = []
                st.session_state.agent_logs           = {}
                st.session_state.metrics              = {"agents_run": 0, "llm_calls": 0, "status": "Executing…"}

                config = {"configurable": {"thread_id": st.session_state.thread_id}}
                initial_state = {
                    "messages":        [HumanMessage(content=user_query_input)],
                    "user_query":      user_query_input,
                    "user_id":         st.session_state.thread_id,
                    "flight_results":  "",
                    "hotel_results":   "",
                    "weather_results": "",
                    "budget_results":  "",
                    "itinerary":       "",
                    "llm_calls":       0,
                }

                st.markdown("##### ⚡ Live Multi-Agent Execution Stream")

                agents_count = 0
                total_llm_calls = 0
                interrupt_triggered = False

                try:
                    for chunk in app.stream(initial_state, config=config, stream_mode="updates"):

                        # Handle LangGraph Human Approval Interrupt
                        if "__interrupt__" in chunk:
                            interrupt_triggered = True
                            raw_val = chunk["__interrupt__"]
                            if isinstance(raw_val, (list, tuple)) and len(raw_val) > 0:
                                payload = raw_val[0].value if hasattr(raw_val[0], "value") else raw_val[0]
                            else:
                                payload = raw_val

                            if isinstance(payload, dict):
                                st.session_state.draft_itinerary = payload.get("draft_itinerary", "")
                                st.session_state.approval_request = payload.get("approval_request", "")
                            else:
                                st.session_state.draft_itinerary = st.session_state.collected.get("itinerary", "")
                                st.session_state.approval_request = "Please review your draft schedule."

                            st.session_state.waiting_for_approval = True
                            st.session_state.metrics["status"] = "⏳ Human Review Required"
                            break

                        # Process Individual Agent Node Outputs
                        for node_name, state_update in chunk.items():
                            icon, label, desc = AGENT_META.get(node_name, ("🔧", node_name, "Specialist agent task"))
                            with st.status(f"{icon}  {label}", state="complete", expanded=False):
                                st.caption(desc)

                                if node_name == "supervisor":
                                    reasoning = state_update.get("supervisor_reasoning", "")
                                    selected = state_update.get("selected_agents", [])
                                    st.session_state.supervisor_reasoning = reasoning
                                    st.session_state.selected_agents = selected
                                    st.session_state.collected["supervisor_reasoning"] = reasoning
                                    if reasoning:
                                        st.markdown(f"**Supervisor Analysis:** {reasoning}")
                                    if selected:
                                        st.markdown(f"**Activated Specialists:** `{'` · `'.join(selected)}`")

                                elif node_name == "flight_agent":
                                    text = state_update.get("flight_results", "")
                                    st.session_state.collected["flight_results"] = text
                                    st.markdown(text or "_No flight routes returned._")
                                    agents_count += 1

                                elif node_name == "hotel_agent":
                                    text = state_update.get("hotel_results", "")
                                    st.session_state.collected["hotel_results"] = text
                                    st.markdown(text or "_No accommodation listings returned._")
                                    agents_count += 1

                                elif node_name == "weather_agent":
                                    text = state_update.get("weather_results", "")
                                    st.session_state.collected["weather_results"] = text
                                    st.markdown(text or "_No weather reports returned._")
                                    agents_count += 1

                                elif node_name == "budget_agent":
                                    text = state_update.get("budget_results", "")
                                    st.session_state.collected["budget_results"] = text
                                    st.markdown(text or "_No cost analysis returned._")
                                    agents_count += 1

                                elif node_name == "itinerary_agent":
                                    text = state_update.get("itinerary", "")
                                    st.session_state.collected["itinerary"] = text
                                    if not st.session_state.draft_itinerary:
                                        st.session_state.draft_itinerary = text
                                    st.markdown(text or "_No draft itinerary generated._")
                                    agents_count += 1

                                elif node_name == "final_response":
                                    text = state_update.get("final_response", "")
                                    st.session_state.final_plan = text
                                    st.session_state.collected["final_response"] = text
                                    st.markdown(text or "_No final plan synthesized._")
                                    agents_count += 1

                            lc = state_update.get("llm_calls", 0)
                            if lc:
                                total_llm_calls = lc

                except Exception as exc:
                    st.error(f"⚠️ Orchestration exception: `{exc}`")

                st.session_state.metrics["agents_run"] = agents_count
                st.session_state.metrics["llm_calls"]  = total_llm_calls
                st.session_state.collected["agents_run"] = agents_count
                st.session_state.collected["llm_calls"]  = total_llm_calls
                st.session_state.collected["conv_name"]  = conv_title

                if not interrupt_triggered and not st.session_state.waiting_for_approval:
                    st.session_state.run_complete = True
                    st.session_state.metrics["status"] = "✅ Complete"
                    st.session_state.trip_history.append({
                        "name": conv_title,
                        "query": user_query_input,
                        "date": datetime.now().strftime("%d %b %Y, %H:%M"),
                        "thread": st.session_state.thread_id,
                        "final": st.session_state.final_plan[:160],
                        "final_full": st.session_state.final_plan,
                    })

                st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# RIGHT COLUMN: DISCOVERY, LIVE AGENT STATUS & EXPERIENCES
# ══════════════════════════════════════════════════════════════════════════════

with right_col:

    # ── Smart Picks Section ──────────────────────────────────────────────────
    st.markdown("""
    <div style="font-family:'Poppins',sans-serif; font-size:1.05rem; font-weight:800; color:#1a1a2e; margin-bottom:0.1rem;">
        Smart picks for you
    </div>
    <div style="font-size:0.75rem; color:#8b92a5; margin-bottom:0.8rem;">
        Curated based on traveler trends and live availability
    </div>
    """, unsafe_allow_html=True)

    for p_idx, (name, img_url, tag, prompt_str) in enumerate(SMART_PICKS):
        st.markdown(f"""
        <div style="border-radius:14px; overflow:hidden; position:relative; height:85px; margin-bottom:0.4rem; box-shadow:0 2px 10px rgba(0,0,0,0.06);">
            <img src="{img_url}" style="width:100%; height:100%; object-fit:cover; filter:brightness(0.7);"/>
            <div style="position:absolute; bottom:8px; left:10px; color:#fff; font-size:0.82rem; font-weight:700;">{name}</div>
            <div style="position:absolute; top:8px; right:10px; background:rgba(124,58,237,0.85); color:#fff; font-size:0.62rem; font-weight:700; padding:1px 6px; border-radius:10px;">{tag}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"✈️ Plan {name.split()[1] if ' ' in name else name}", key=f"btn_smart_pick_{p_idx}", use_container_width=True):
            new_thread(prompt_str)
            st.rerun()

    st.markdown("<hr style='margin:1rem 0;'>", unsafe_allow_html=True)

    # ── Continue Planning Card ───────────────────────────────────────────────
    st.markdown("""
    <div style="font-family:'Poppins',sans-serif; font-size:1.05rem; font-weight:800; color:#1a1a2e; margin-bottom:0.1rem;">
        Continue Planning
    </div>
    <div style="font-size:0.75rem; color:#8b92a5; margin-bottom:0.7rem;">
        Pick up right where your last plan completed
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.trip_history:
        recent = st.session_state.trip_history[-1]
        st.markdown(f"""
        <div style="background:linear-gradient(135deg, #7c3aed 0%, #a855f7 100%); border-radius:16px; padding:1.1rem; color:#fff; margin-bottom:0.6rem; box-shadow:0 4px 16px rgba(124,58,237,0.25);">
            <div style="font-size:0.7rem; text-transform:uppercase; letter-spacing:0.1em; opacity:0.85;">Most Recent Plan</div>
            <div style="font-size:1.1rem; font-weight:800; margin:0.2rem 0;">📍 {recent['name']}</div>
            <div style="font-size:0.76rem; opacity:0.9;">{recent['date']}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("📖 View Recent Plan Details", key="btn_view_recent_rp", use_container_width=True):
            st.session_state.conv_name = recent['name']
            st.session_state.active_query = recent['query']
            st.session_state.final_plan = recent.get('final_full', recent.get('final', ''))
            st.session_state.collected['final_response'] = st.session_state.final_plan
            st.session_state.run_complete = True
            st.session_state.current_nav = "Chats"
            st.rerun()
    else:
        st.markdown("""
        <div style="background:linear-gradient(135deg, #7c3aed 0%, #a855f7 100%); border-radius:16px; padding:1.1rem; color:#fff; margin-bottom:0.6rem; box-shadow:0 4px 16px rgba(124,58,237,0.25);">
            <div style="font-size:0.7rem; text-transform:uppercase; letter-spacing:0.1em; opacity:0.85;">Quick Start</div>
            <div style="font-size:1.05rem; font-weight:800; margin:0.2rem 0;">Japan Spring Expedition</div>
            <div style="font-size:0.76rem; opacity:0.9;">Tokyo, Kyoto & Mt. Fuji</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🚀 Load Sample Itinerary", key="btn_sample_japan", use_container_width=True):
            new_thread("Plan a complete 7-day Japan trip from Delhi under ₹2 Lakhs for 2 adults, focusing on cherry blossoms, cultural sights in Tokyo and Kyoto, and bullet trains.")
            st.rerun()

    st.markdown("<hr style='margin:1rem 0;'>", unsafe_allow_html=True)

    # ── Get Inspired Section ─────────────────────────────────────────────────
    insp_head_l, insp_head_r = st.columns([2, 1])
    with insp_head_l:
        st.markdown("""
        <div style="font-family:'Poppins',sans-serif; font-size:1.05rem; font-weight:800; color:#1a1a2e;">
            Get Inspired
        </div>
        """, unsafe_allow_html=True)
    with insp_head_r:
        st.markdown('<div class="see-all-btn">', unsafe_allow_html=True)
        if st.button("See All ➔", key="btn_see_all_inspiration", help="Open Inspiration Tab"):
            st.session_state.current_nav = "Inspiration"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    for i_idx, (name, img_url, p_str) in enumerate(INSPIRE_PICKS):
        st.markdown(f"""
        <div style="border-radius:14px; overflow:hidden; position:relative; height:80px; margin-bottom:0.35rem; box-shadow:0 2px 8px rgba(0,0,0,0.06);">
            <img src="{img_url}" style="width:100%; height:100%; object-fit:cover; filter:brightness(0.7);"/>
            <div style="position:absolute; bottom:8px; left:10px; color:#fff; font-size:0.82rem; font-weight:700;">{name}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"✨ Plan {name.split()[0]} Experience", key=f"btn_inspire_plan_{i_idx}", use_container_width=True):
            new_thread(p_str)
            st.rerun()

    st.markdown("<hr style='margin:1rem 0;'>", unsafe_allow_html=True)

    # ── Live 8-Stage Agent Pipeline Track ────────────────────────────────────
    st.markdown("""
    <div style="font-family:'Poppins',sans-serif; font-size:1.05rem; font-weight:800; color:#1a1a2e; margin-bottom:0.1rem;">
        ⚡ Agent Orchestration Track
    </div>
    <div style="font-size:0.75rem; color:#8b92a5; margin-bottom:0.6rem;">
        Real-time pipeline monitoring
    </div>
    """, unsafe_allow_html=True)

    pipeline_stages = [
        ("🧭", "Supervisor", "supervisor"),
        ("✈️", "Flight Agent", "flight_agent"),
        ("🏨", "Hotel Agent", "hotel_agent"),
        ("🌤️", "Weather Agent", "weather_agent"),
        ("💰", "Budget Agent", "budget_agent"),
        ("🗓️", "Itinerary Agent", "itinerary_agent"),
        ("👤", "Human Verification", "human_approval"),
        ("🎯", "Final Response", "final_response"),
    ]

    c = st.session_state.collected
    for icon, label, stage_key in pipeline_stages:
        is_completed = False
        if stage_key == "supervisor" and c.get("supervisor_reasoning"):
            is_completed = True
        elif stage_key == "flight_agent" and c.get("flight_results"):
            is_completed = True
        elif stage_key == "hotel_agent" and c.get("hotel_results"):
            is_completed = True
        elif stage_key == "weather_agent" and c.get("weather_results"):
            is_completed = True
        elif stage_key == "budget_agent" and c.get("budget_results"):
            is_completed = True
        elif stage_key == "itinerary_agent" and c.get("itinerary"):
            is_completed = True
        elif stage_key == "human_approval" and st.session_state.run_complete:
            is_completed = True
        elif stage_key == "final_response" and c.get("final_response"):
            is_completed = True

        status_dot = "🟢" if is_completed else "⚪"
        text_weight = "700" if is_completed else "500"
        text_color = "#1a1a2e" if is_completed else "#8b92a5"

        st.markdown(f"""
        <div style="display:flex; justify-content:space-between; align-items:center; padding:0.25rem 0; font-size:0.82rem; border-bottom:1px solid #eef1f8;">
            <span>{icon} <span style="font-weight:{text_weight}; color:{text_color};">{label}</span></span>
            <span>{status_dot}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Experience Banner ────────────────────────────────────────────────────
    st.markdown("""
    <div style="background:linear-gradient(135deg, #7c3aed, #a855f7); border-radius:16px; padding:1rem 1.2rem; text-align:center; box-shadow:0 4px 16px rgba(124,58,237,0.25);">
        <div style="font-size:1.1rem; font-weight:800; color:#fff; margin-bottom:0.25rem;">
            🌟 Chase the Experiences
        </div>
        <div style="font-size:0.78rem; color:rgba(255,255,255,0.85); line-height:1.5;">
            Life is short. The world is vast.<br>Plan smarter with Voyager AI.
        </div>
    </div>
    """, unsafe_allow_html=True)
