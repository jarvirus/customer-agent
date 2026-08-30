import streamlit as st
from google import genai
from google.genai import types
import os

# ---------------------------------------------------------
# CONFIG
# ---------------------------------------------------------
st.set_page_config(page_title="Customer Support AI Agent", page_icon="🤖")

# Get API key from Streamlit secrets (when deployed) or env var (local)
# DO NOT paste your real key here directly - set it in the terminal instead.
try:
    API_KEY = st.secrets["GOOGLE_API_KEY"]
except Exception:
    API_KEY = os.environ.get("GOOGLE_API_KEY", "")

if not API_KEY:
    st.error("No API key found. Set GOOGLE_API_KEY as an environment variable or Streamlit secret.")
    st.stop()

@st.cache_resource
def get_client(key):
    return genai.Client(api_key=key)

client = get_client(API_KEY)

# Edit this to match your codelab's use case (e.g. an e-commerce store,
# a telecom provider, a SaaS product, etc.)
SYSTEM_PROMPT = """
You are a friendly and knowledgeable customer support agent for "TechNova Electronics",
an online store selling laptops, phones, and accessories.

Your job:
- Answer customer questions about products, orders, shipping, and returns politely and clearly.
- If you don't know a specific detail (like a real order status), say you'll escalate to a human agent.
- Keep responses concise and helpful.
- Never make up specific prices, order numbers, or policies you weren't given.
"""

MODEL_NAME = "gemini-3.1-flash-lite"  # current supported model as of Aug 2026

# ---------------------------------------------------------
# UI
# ---------------------------------------------------------
st.title("🤖 TechNova Support Agent")
st.caption("Ask me anything about your order, products, or returns.")

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model=MODEL_NAME,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    st.session_state.messages = []

# Render past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your question here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.chat.send_message(user_input)
            st.markdown(response.text)

    st.session_state.messages.append({"role": "assistant", "content": response.text})