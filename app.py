import streamlit as st
import os
from ingest import load_and_chunk
from vectorstore import build_vectorstore, load_vectorstore
from retrieval import get_retriever, answer_question

st.set_page_config(
    page_title="Ask The Vedas",
    page_icon="🕉️",
    layout="wide"
)

# ── Custom CSS ──
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Inter:wght@300;400;500&display=swap');

/* Background */
.stApp {
    background: linear-gradient(135deg, #0a0a0a 0%, #111111 50%, #0d0d0d 100%);
    color: #f0e6cc;
}

/* Hide streamlit default elements */
#MainMenu, footer, header {visibility: hidden;}
.stDeployButton {display: none;}

/* Main title area */
.main-title {
    text-align: center;
    padding: 2rem 0 1rem 0;
    font-family: 'Cinzel', serif;
}
.main-title h1 {
    font-size: 3.5rem;
    font-weight: 700;
    background: linear-gradient(90deg, #c9a84c, #f5d78e, #c9a84c);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 3px;
    margin-bottom: 0.3rem;
}
.main-title p {
    color: #a89060;
    font-family: 'Inter', sans-serif;
    font-size: 1rem;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* Divider */
.gold-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #c9a84c, transparent);
    margin: 1rem auto;
    width: 60%;
}

/* Chat messages */
.stChatMessage {
    background: rgba(20,20,20,0.9) !important;
    border: 1px solid rgba(201,168,76,0.25) !important;
    border-radius: 12px !important;
    margin: 0.5rem 0 !important;
    padding: 1rem !important;
    color: #f0e6cc !important;
}

/* User message */
.stChatMessage[data-testid="user-message"] {
    background: rgba(201,168,76,0.15) !important;
    border-color: rgba(201,168,76,0.5) !important;
    color: #ffffff !important;
}

/* All text inside chat */
.stChatMessage p, .stChatMessage div {
    color: #f0e6cc !important;
    font-size: 1rem !important;
    line-height: 1.7 !important;
}
            
/* Chat input */
.stChatInput, [data-testid="stChatInput"] {
    background: #1a1a1a !important;
    border: 1px solid rgba(201,168,76,0.4) !important;
    border-radius: 12px !important;
}
.stChatInput textarea, [data-testid="stChatInput"] textarea {
    background: #1a1a1a !important;
    color: #ffffff !important;
    font-size: 1rem !important;
}

/* User question text - make it bright white */
[data-testid="stChatMessageContent"] p {
    color: #ffffff !important;
    font-size: 1rem !important;
}
}
.stChatInput textarea {
    color: #f0e6cc !important;
    background: transparent !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d0d0d, #111111) !important;
    border-right: 1px solid rgba(201,168,76,0.2) !important;
}
[data-testid="stSidebar"] * {
    color: #c9a84c !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #c9a84c, #f5d78e) !important;
    color: #0a0a0a !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-family: 'Inter', sans-serif !important;
    letter-spacing: 1px !important;
    padding: 0.5rem 1.5rem !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 20px rgba(201,168,76,0.4) !important;
}

/* Success/info messages */
.stSuccess {
    background: rgba(201,168,76,0.1) !important;
    border: 1px solid rgba(201,168,76,0.3) !important;
    color: #f5d78e !important;
    border-radius: 8px !important;
}
.stInfo {
    background: rgba(201,168,76,0.05) !important;
    border: 1px solid rgba(201,168,76,0.2) !important;
    color: #a89060 !important;
    border-radius: 8px !important;
}

/* Spinner */
.stSpinner > div {
    border-top-color: #c9a84c !important;
}

/* Expander */
.streamlit-expanderHeader {
    background: rgba(201,168,76,0.05) !important;
    border: 1px solid rgba(201,168,76,0.2) !important;
    border-radius: 8px !important;
    color: #c9a84c !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0a0a; }
::-webkit-scrollbar-thumb {
    background: #c9a84c;
    border-radius: 3px;
}

/* Om symbol decoration */
.om-decoration {
    text-align: center;
    font-size: 2rem;
    margin: 0.5rem 0;
    opacity: 0.4;
}
</style>
""", unsafe_allow_html=True)

# ── Header ──
st.markdown("""
<div class="main-title">
    <div class="om-decoration">🕉</div>
    <h1>ASK THE VEDAS</h1>
    <p>Ancient Wisdom · Modern Interface</p>
</div>
<div class="gold-divider"></div>
""", unsafe_allow_html=True)

# ── Sidebar ──
with st.sidebar:
    st.markdown("### ⚙️ Setup")
    st.markdown("---")

    if st.button("📚 Index the Veda Text"):
        with st.spinner("Reading ancient texts..."):
            chunks = load_and_chunk("data/rigveda.txt")
            build_vectorstore(chunks)
            st.success(f"✨ Indexed {len(chunks)} passages!")

    st.markdown("---")
    st.markdown("**How to use:**")
    st.markdown("① Index the text above")
    st.markdown("② Ask any question below")
    st.markdown("---")
    st.markdown("**Sample Questions:**")
    st.markdown("• What is Dharma?")
    st.markdown("• Tell me about Ayurveda")
    st.markdown("• Who was Chanakya?")
    st.markdown("• What did Vedas say about water?")
    st.markdown("• Ancient Indian mathematics")

# ── Chat ──
if os.path.exists("faiss_index"):
    vectorstore = load_vectorstore()
    retriever = get_retriever(vectorstore, k=3)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Welcome message
    if not st.session_state.messages:
        st.markdown("""
        <div style='text-align:center; padding: 3rem 0; color: #a89060;'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>📜</div>
            <p style='font-size: 1.1rem; letter-spacing: 1px;'>
                The ancient wisdom of the Vedas awaits your questions
            </p>
            <p style='font-size: 0.85rem; opacity: 0.6;'>
                Ask about Dharma, Ayurveda, Astronomy, Chanakya, Yoga and more
            </p>
        </div>
        """, unsafe_allow_html=True)

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    if query := st.chat_input("🕉️  Ask the Vedas anything..."):
        st.session_state.messages.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.write(query)

        with st.chat_message("assistant"):
            with st.spinner("Consulting ancient wisdom..."):
                answer, source_docs = answer_question(query, retriever)
            st.write(answer)
            with st.expander("📜 View source passages"):
                for i, doc in enumerate(source_docs, 1):
                    st.markdown(f"**Passage {i}:** {doc.page_content[:300]}...")

        st.session_state.messages.append({"role": "assistant", "content": answer})

else:
    st.markdown("""
    <div style='text-align:center; padding: 3rem 0; color: #a89060;'>
        <div style='font-size: 3rem; margin-bottom: 1rem;'>⚡</div>
        <p style='font-size: 1rem;'>Click <b style='color:#c9a84c'>Index the Veda Text</b> in the sidebar to begin</p>
    </div>
    """, unsafe_allow_html=True)