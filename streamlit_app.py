"""
streamlit_app.py
----------------
Web-based UI for the Mental Health Chatbot using Streamlit.

This is the OPTIONAL WEB UI enhancement (as per INT428 manual - Optional Enhancements).
Run with: streamlit run streamlit_app.py

Covers syllabus topics:
- Unit I: AI Applications - web-based AI system
- Unit VI: AI tools and visualization (Streamlit as AI UI framework)
"""

import os
import sys
import streamlit as st

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

from config import ModelConfig, DomainConfig
from memory import ConversationMemory
from prompt_engine import PromptEngine


# ─── Page Configuration ───────────────────────────────────────────────────────
st.set_page_config(
    page_title="MindBot - Mental Health Support",
    page_icon="🧠",
    layout="centered",
)

# ─── Custom CSS Styling ───────────────────────────────────────────────────────
st.markdown("""
<style>
.bot-msg   { background:#e8f4fd; border-radius:12px; padding:12px 16px; margin:8px 0; }
.user-msg  { background:#f0f9f0; border-radius:12px; padding:12px 16px; margin:8px 0; text-align:right; }
.crisis-box{ background:#ffe4e4; border:2px solid #ff6b6b; border-radius:12px; padding:16px; }
.mood-bar  { font-family: monospace; }
</style>
""", unsafe_allow_html=True)


# ─── Session State Initialization ─────────────────────────────────────────────
if "memory" not in st.session_state:
    st.session_state.memory = ConversationMemory(max_turns=10)

if "domain" not in st.session_state:
    st.session_state.domain = DomainConfig()

if "prompt_engine" not in st.session_state:
    st.session_state.prompt_engine = PromptEngine(st.session_state.domain)

if "config" not in st.session_state:
    st.session_state.config = ModelConfig()

if "messages_display" not in st.session_state:
    st.session_state.messages_display = []


# ─── Helper: Call OpenAI API ──────────────────────────────────────────────────
def get_bot_response(user_msg: str) -> str:
    """Call OpenAI API and return response string."""
    domain = st.session_state.domain
    memory = st.session_state.memory
    config = st.session_state.config
    prompt_engine = st.session_state.prompt_engine

    # Crisis check
    if any(kw in user_msg.lower() for kw in domain.crisis_keywords):
        return domain.crisis_response

    messages = prompt_engine.build_messages(user_msg, memory.get_history())

    try:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        response = client.chat.completions.create(
            model=config.model_name,
            messages=messages,
            temperature=config.temperature,
            top_p=config.top_p,
            max_tokens=config.max_tokens,
        )
        reply = response.choices[0].message.content.strip()
    except Exception as e:
        reply = f"⚠️ Connection error: {str(e)}"

    memory.add_turn(user_msg, reply)
    return reply


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("⚙️ Settings")

    st.subheader("Model Configuration")
    temp = st.slider("Temperature", 0.0, 1.5, st.session_state.config.temperature, 0.05,
                     help="Controls response creativity. Lower = more factual, Higher = more expressive.")
    top_p = st.slider("Top-p", 0.1, 1.0, st.session_state.config.top_p, 0.05,
                      help="Nucleus sampling. Controls vocabulary diversity.")
    st.session_state.config.temperature = temp
    st.session_state.config.top_p = top_p

    st.divider()

    st.subheader("📊 Mood Tracker")
    mood_score = st.slider("Current Mood (1-10)", 1, 10, 5)
    mood_note = st.text_input("What's contributing to this?", placeholder="Optional note...")
    if st.button("Log Mood"):
        st.session_state.memory.log_mood(mood_score, mood_note)
        st.success(f"Mood {mood_score}/10 logged!")

    mood_log = st.session_state.memory.get_mood_trend()
    if mood_log:
        avg = st.session_state.memory.get_mood_average()
        st.caption(f"Session average: **{avg}/10** over {len(mood_log)} entries")
        for entry in mood_log[-3:]:
            bar = "█" * entry["score"] + "░" * (10 - entry["score"])
            st.markdown(f"`{bar}` {entry['score']}/10")

    st.divider()

    if st.button("🗑️ Reset Conversation"):
        st.session_state.memory.clear()
        st.session_state.messages_display.clear()
        st.rerun()

    st.divider()
    st.caption("🆘 **Crisis Helplines (India)**")
    st.caption("iCall: 9152987821")
    st.caption("Vandrevala: 1860-2662-345")
    st.caption("AASRA: 98204 66627")


# ─── Main Chat Area ───────────────────────────────────────────────────────────
st.title("🧠 MindBot — Mental Health Support")
st.caption("A compassionate AI companion | INT428 Project | Not a substitute for professional help")

# Disclaimer
st.info(
    "💙 I'm here to listen and support you. I'm an AI, not a licensed therapist. "
    "For serious concerns, please speak to a mental health professional.",
    icon="ℹ️"
)

# Display chat history
for msg in st.session_state.messages_display:
    if msg["role"] == "user":
        st.markdown(f'<div class="user-msg">🧑 **You:** {msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-msg">🤖 **MindBot:** {msg["content"]}</div>', unsafe_allow_html=True)

# Input area
user_input = st.chat_input("How are you feeling today?")

if user_input:
    # Display user message
    st.session_state.messages_display.append({"role": "user", "content": user_input})

    # Get and display bot response
    with st.spinner("MindBot is thinking..."):
        response = get_bot_response(user_input)

    st.session_state.messages_display.append({"role": "assistant", "content": response})
    st.rerun()
