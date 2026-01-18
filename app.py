import streamlit as st
import requests
import re

# ----------------------------
# Page setup
# ----------------------------
st.set_page_config(page_title="AI Chatbot", layout="centered")
st.title("🤖 AI Chatbot")
st.write("ChatGPT-style AI chatbot using Ollama + LLM (Final Version)")

# ----------------------------
# Helpers
# ----------------------------
def is_greeting(text):
    return text.lower().strip() in ["hi", "hello", "hey", "hii", "hola"]

# ----------------------------
# Session state
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# Top controls
# ----------------------------
col1, col2 = st.columns(2)

with col1:
    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

with col2:
    if st.button("💾 Save Chat"):
        with open("chat_history.txt", "w", encoding="utf-8") as f:
            for m in st.session_state.messages:
                f.write(f"{m['role']}: {m['content']}\n")

model = st.selectbox(
    "Select AI Model",
    ["tinyllama", "phi3", "gemma:2b"]
)

style = st.selectbox(
    "Answer Style",
    ["Simple", "Detailed", "Technical"]
)

OLLAMA_URL = "http://localhost:11434/api/generate"

# ----------------------------
# Show chat history
# ----------------------------
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"**🧑 You:** {msg['content']}")
    else:
        st.markdown(f"**🤖 Bot:** {msg['content']}")

# ----------------------------
# Input form
# ----------------------------
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("You:")
    send = st.form_submit_button("Send")

# ----------------------------
# On send
# ----------------------------
if send and user_input.strip():

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Greeting handling (human-like)
    if is_greeting(user_input):
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Hello 👋 I'm here to help. What would you like to know?"
        })
        st.rerun()

    # Use last 6 messages (ChatGPT-like memory)
    recent = st.session_state.messages[-6:]

    # ----------------------------
    # ChatGPT-style system prompt
    # ----------------------------
    prompt = (
        "You are a ChatGPT-like AI assistant. "
        "You are calm, polite, intelligent, and helpful. "
        "You answer in well-structured paragraphs. "
        "Use bullet points when useful. "
        "Explain step by step for technical topics. "
        "Keep answers short for simple questions and detailed for complex ones. "
        "Never repeat the user's question. "
        "Never stop mid sentence.\n\n"
        f"Answer style: {style}\n\n"
    )

    for m in recent:
        if m["role"] == "user":
            prompt += f"User: {m['content']}\n"
        else:
            prompt += f"Assistant: {m['content']}\n"

    prompt += "Assistant:"

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,   # stable
        "options": {
            "num_predict": 250,  # full answers
            "temperature": 0.4
        }
    }

    with st.spinner("🤖 AI is thinking..."):
        r = requests.post(OLLAMA_URL, json=payload)

    if r.status_code == 200:
        raw = r.json().get("response", "").strip()
        raw = re.sub(r"(User:|Assistant:)", "", raw).strip()

        # Formatting like ChatGPT
        raw = raw.replace("\n\n", "\n\n• ")

        st.session_state.messages.append({
            "role": "assistant",
            "content": raw
        })
    else:
        st.session_state.messages.append({
            "role": "assistant",
            "content": "⚠️ Error: Ollama is not running"
        })

    st.rerun()
