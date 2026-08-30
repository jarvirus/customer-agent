# TechNova Support Agent

A customer-facing AI support agent built with **Streamlit** and **Google Gemini**, created for the [Track 1] Build and Deploy a Customer-Facing AI Agent codelab.

## Live Demo

🔗 [https://customer-agentgit-7zsutgkspcg4o5qm25y7pc.streamlit.app](https://customer-agentgit-7zsutgkspcg4o5qm25y7pc.streamlit.app)

## What it does

The agent acts as a support representative for "TechNova Electronics," an online store selling laptops, phones, and accessories. It can:

- Answer customer questions about products, orders, shipping, and returns
- Politely escalate when it doesn't know a specific detail (e.g. real order status)
- Maintain conversation context across multiple turns in a chat session

## Tech Stack

- **Frontend/UI:** Streamlit (`st.chat_message`, `st.chat_input`)
- **AI Model:** Google Gemini (`gemini-3.1-flash-lite`) via the `google-genai` SDK
- **Language:** Python
- **Deployment:** Streamlit Community Cloud

## How it works

1. A system prompt defines the agent's role, business context, and behavior rules.
2. `google-genai`'s `client.chats.create()` starts a persistent chat session that remembers prior messages.
3. Streamlit renders the conversation as chat bubbles and sends each new user message to Gemini for a response.
4. The Gemini client is cached with `@st.cache_resource` so it survives Streamlit's re-runs without breaking the connection.

## Running it locally

```bash
git clone https://github.com/jarvirus/customer-agent.git
cd customer-agent
pip install -r requirements.txt
```

Set your Gemini API key as an environment variable (get one free at [aistudio.google.com](https://aistudio.google.com)):

```bash
# Windows PowerShell
$env:GOOGLE_API_KEY="your_key_here"

# macOS/Linux
export GOOGLE_API_KEY="your_key_here"
```

Then run:

```bash
python -m streamlit run app.py
```

## Deployment

Deployed on [Streamlit Community Cloud](https://share.streamlit.io). The API key is stored securely as a Streamlit secret (`GOOGLE_API_KEY`) rather than in the code.

## Project Files

- `app.py` — main Streamlit application
- `requirements.txt` — Python dependencies
