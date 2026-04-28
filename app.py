import streamlit as st
import asyncio
from client.agent_client import ask_agent

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MCP Agent",
    page_icon="⬡",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background: #0a0a0f !important;
    font-family: 'DM Mono', monospace;
}

[data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
}

[data-testid="stHeader"] { display: none !important; }
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
footer { display: none !important; }
#MainMenu { display: none !important; }

/* ── Main container ── */
[data-testid="stMain"] {
    background: #0a0a0f !important;
    padding: 0 !important;
}

.block-container {
    max-width: 780px !important;
    padding: 0 24px 120px 24px !important;
    margin: 0 auto !important;
    background: transparent !important;
}

/* ── Header ── */
.agent-header {
    padding: 52px 0 36px 0;
    text-align: left;
    border-bottom: 1px solid #1e1e2e;
    margin-bottom: 36px;
}

.agent-header .badge {
    display: inline-block;
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    font-weight: 500;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #6ee7b7;
    background: rgba(110, 231, 183, 0.08);
    border: 1px solid rgba(110, 231, 183, 0.2);
    padding: 4px 12px;
    border-radius: 2px;
    margin-bottom: 18px;
}

.agent-header h1 {
    font-family: 'Syne', sans-serif;
    font-size: 42px;
    font-weight: 800;
    color: #f0f0f5;
    letter-spacing: -0.03em;
    line-height: 1.05;
    margin-bottom: 10px;
}

.agent-header h1 span {
    color: #6ee7b7;
}

.agent-header p {
    font-size: 13px;
    color: #4a4a6a;
    letter-spacing: 0.02em;
    font-weight: 300;
}

/* ── Tool pills ── */
.tools-row {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 32px;
}

.tool-pill {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    font-weight: 500;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #888aaa;
    background: #13131f;
    border: 1px solid #1e1e2e;
    padding: 5px 12px;
    border-radius: 2px;
}

.tool-pill .dot {
    display: inline-block;
    width: 5px;
    height: 5px;
    border-radius: 50%;
    background: #6ee7b7;
    margin-right: 6px;
    vertical-align: middle;
    position: relative;
    top: -1px;
}

/* ── Chat messages ── */
.chat-wrap {
    display: flex;
    flex-direction: column;
    gap: 20px;
    margin-bottom: 28px;
}

.msg {
    display: flex;
    gap: 14px;
    align-items: flex-start;
    animation: fadeSlide 0.25s ease;
}

@keyframes fadeSlide {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}

.msg.user { flex-direction: row-reverse; }

.msg-avatar {
    width: 28px;
    height: 28px;
    border-radius: 4px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    flex-shrink: 0;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
}

.msg.user .msg-avatar {
    background: #6ee7b7;
    color: #0a0a0f;
}

.msg.agent .msg-avatar {
    background: #1e1e2e;
    color: #6ee7b7;
    border: 1px solid #2a2a3e;
}

.msg-bubble {
    max-width: 88%;
    padding: 14px 18px;
    border-radius: 4px;
    font-size: 13.5px;
    line-height: 1.7;
    font-weight: 400;
}

.msg.user .msg-bubble {
    background: #6ee7b7;
    color: #0a0a0f;
    font-family: 'DM Mono', monospace;
    border-radius: 4px 4px 2px 4px;
}

.msg.agent .msg-bubble {
    background: #13131f;
    color: #c8c8e0;
    border: 1px solid #1e1e2e;
    font-family: 'DM Mono', monospace;
    border-radius: 4px 4px 4px 2px;
}

/* ── Thinking state ── */
.thinking-wrap {
    display: flex;
    gap: 14px;
    align-items: center;
    padding: 8px 0;
}

.thinking-avatar {
    width: 28px;
    height: 28px;
    border-radius: 4px;
    background: #1e1e2e;
    border: 1px solid #2a2a3e;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    color: #6ee7b7;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    flex-shrink: 0;
}

.thinking-dots {
    display: flex;
    gap: 5px;
    align-items: center;
    background: #13131f;
    border: 1px solid #1e1e2e;
    padding: 12px 18px;
    border-radius: 4px;
}

.thinking-dots span {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #6ee7b7;
    display: inline-block;
    animation: blink 1.2s infinite;
}

.thinking-dots span:nth-child(2) { animation-delay: 0.2s; }
.thinking-dots span:nth-child(3) { animation-delay: 0.4s; }

@keyframes blink {
    0%, 80%, 100% { opacity: 0.15; transform: scale(0.85); }
    40%            { opacity: 1;    transform: scale(1); }
}

/* ── Divider ── */
.chat-divider {
    border: none;
    border-top: 1px solid #1e1e2e;
    margin: 8px 0 28px 0;
}

/* ── Input area ── */
.stTextInput > div > div {
    background: #13131f !important;
    border: 1px solid #2a2a3e !important;
    border-radius: 4px !important;
    color: #f0f0f5 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 13px !important;
    padding: 14px 18px !important;
    transition: border-color 0.2s ease !important;
}

.stTextInput > div > div:focus-within {
    border-color: #6ee7b7 !important;
    box-shadow: 0 0 0 2px rgba(110,231,183,0.08) !important;
}

.stTextInput > div > div > input {
    color: #f0f0f5 !important;
    background: transparent !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 13px !important;
    caret-color: #6ee7b7 !important;
}

.stTextInput > div > div > input::placeholder {
    color: #3a3a5a !important;
}

.stTextInput label { display: none !important; }

/* ── Buttons ── */
.stButton > button {
    background: #6ee7b7 !important;
    color: #0a0a0f !important;
    border: none !important;
    border-radius: 4px !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 12px !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    padding: 14px 28px !important;
    cursor: pointer !important;
    transition: all 0.15s ease !important;
    width: 100% !important;
}

.stButton > button:hover {
    background: #a7f3d0 !important;
    transform: translateY(-1px) !important;
}

.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Clear button ── */
.clear-btn > button {
    background: transparent !important;
    color: #3a3a5a !important;
    border: 1px solid #1e1e2e !important;
    font-size: 11px !important;
    padding: 10px 20px !important;
    letter-spacing: 0.1em !important;
}

.clear-btn > button:hover {
    color: #888aaa !important;
    border-color: #2a2a3e !important;
    background: transparent !important;
    transform: none !important;
}

/* ── Empty state ── */
.empty-state {
    text-align: center;
    padding: 60px 0 40px 0;
    color: #2a2a3e;
}

.empty-state .icon {
    font-size: 32px;
    margin-bottom: 14px;
    opacity: 0.4;
}

.empty-state p {
    font-size: 12px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #2a2a4a;
}

/* ── Suggestion chips ── */
.suggestions {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 32px;
}

.suggestion-chip {
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    color: #4a4a6a;
    background: #13131f;
    border: 1px dashed #2a2a3e;
    padding: 7px 14px;
    border-radius: 2px;
    cursor: pointer;
    transition: all 0.15s ease;
    letter-spacing: 0.04em;
}

.suggestion-chip:hover {
    color: #6ee7b7;
    border-color: rgba(110,231,183,0.3);
    background: rgba(110,231,183,0.05);
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #2a2a3e; border-radius: 2px; }
</style>
""", unsafe_allow_html=True)

# ── Session state ────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "thinking" not in st.session_state:
    st.session_state.thinking = False
if "pending_input" not in st.session_state:
    st.session_state.pending_input = None

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="agent-header">
    <div class="badge">⬡ MCP · LangChain · Qwen3</div>
    <h1>Agent<span>.</span></h1>
    <p>weather · calculator · web search · natural language</p>
</div>
""", unsafe_allow_html=True)

# ── Tool pills ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="tools-row">
    <div class="tool-pill"><span class="dot"></span>weather</div>
    <div class="tool-pill"><span class="dot"></span>calculate</div>
    <div class="tool-pill"><span class="dot"></span>add</div>
    <div class="tool-pill"><span class="dot"></span>subtract</div>
    <div class="tool-pill"><span class="dot"></span>multiply</div>
    <div class="tool-pill"><span class="dot"></span>sine</div>
    <div class="tool-pill"><span class="dot"></span>search</div>
</div>
""", unsafe_allow_html=True)

# ── Suggestion chips (only when empty) ───────────────────────────────────────
SUGGESTIONS = [
    "weather in Tokyo",
    "9 * 8 + 47 - 3",
    "what is MCP?",
    "weather in London",
]

if not st.session_state.messages:
    cols = st.columns(len(SUGGESTIONS))
    for i, (col, suggestion) in enumerate(zip(cols, SUGGESTIONS)):
        with col:
            if st.button(suggestion, key=f"sug_{i}"):
                st.session_state.pending_input = suggestion
                st.rerun()

# ── Chat history ─────────────────────────────────────────────────────────────
if st.session_state.messages:
    st.markdown('<div class="chat-wrap">', unsafe_allow_html=True)
    for msg in st.session_state.messages:
        role = msg["role"]
        content = msg["content"]
        if role == "user":
            st.markdown(f"""
            <div class="msg user">
                <div class="msg-avatar">U</div>
                <div class="msg-bubble">{content}</div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="msg agent">
                <div class="msg-avatar">⬡</div>
                <div class="msg-bubble">{content}</div>
            </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Thinking indicator ───────────────────────────────────────────────────────
thinking_placeholder = st.empty()
if st.session_state.thinking:
    thinking_placeholder.markdown("""
    <div class="thinking-wrap">
        <div class="thinking-avatar">⬡</div>
        <div class="thinking-dots">
            <span></span><span></span><span></span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Input area ───────────────────────────────────────────────────────────────
if st.session_state.messages:
    st.markdown('<hr class="chat-divider">', unsafe_allow_html=True)

col_input, col_send = st.columns([5, 1])
with col_input:
    user_input = st.text_input(
        "message",
        value=st.session_state.pending_input or "",
        placeholder="ask anything — weather, math, search...",
        key="chat_input",
        label_visibility="collapsed"
    )
with col_send:
    send = st.button("Send", key="send_btn")

# Clear button
if st.session_state.messages:
    st.markdown('<div class="clear-btn">', unsafe_allow_html=True)
    if st.button("Clear conversation", key="clear_btn"):
        st.session_state.messages = []
        st.session_state.thinking = False
        st.session_state.pending_input = None
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ── Handle send ──────────────────────────────────────────────────────────────
trigger = (send and user_input.strip()) or (
    st.session_state.pending_input and not send
    and st.session_state.pending_input not in [m["content"] for m in st.session_state.messages if m["role"] == "user"]
)

query = (st.session_state.pending_input or user_input).strip()

if trigger and query:
    st.session_state.pending_input = None
    st.session_state.messages.append({"role": "user", "content": query})
    st.session_state.thinking = True
    st.rerun()

# ── Process pending agent response ───────────────────────────────────────────
if st.session_state.thinking:
    last_msgs = st.session_state.messages
    if last_msgs and last_msgs[-1]["role"] == "user":
        query = last_msgs[-1]["content"]
        try:
            response = asyncio.run(ask_agent(query))
            st.session_state.messages.append({"role": "agent", "content": response})
        except Exception as e:
            st.session_state.messages.append({
                "role": "agent",
                "content": f"⚠ Error: {str(e)}"
            })
        finally:
            st.session_state.thinking = False
            thinking_placeholder.empty()
            st.rerun()