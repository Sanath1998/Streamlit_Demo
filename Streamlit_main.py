import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv



# Store anything secrets in st.secrets()
api_key = st.secrets["OPEN_API_KEY"]
client = OpenAI(api_key=api_key)

# Page config
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS for cool UI
st.markdown("""
<style>
body {
    background: linear-gradient(135deg,#1f1c2c,#928dab);
}

.chat-container {
    background-color: rgba(255,255,255,0.08);
    padding:20px;
    border-radius:15px;
}

.user-bubble {
    background:#4CAF50;
    padding:10px 15px;
    border-radius:15px;
    margin-bottom:10px;
    color:white;
    width:fit-content;
    margin-left:auto;
}

.bot-bubble {
    background:#2b2b2b;
    padding:10px 15px;
    border-radius:15px;
    margin-bottom:10px;
    color:white;
    width:fit-content;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🤖 AI Chatbot")
st.caption("A simple but stylish GPT chatbot")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    model_choice = st.selectbox(
        "Choose a GPT model",
        ["gpt-3.5-turbo", "gpt-4", "gpt-4o-mini"]
    )
    st.info("Select the model and start chatting!")

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f'<div class="user-bubble">{msg["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-bubble">{msg["content"]}</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Input box
user_input = st.chat_input("Type your message...")

if user_input:
    
    # Save user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=model_choice,
            messages=st.session_state.messages
        )

        reply = response.choices[0].message.content

        # Save AI response
        st.session_state.messages.append({"role": "assistant", "content": reply})

        st.rerun()

    except Exception as e:
        st.error(f"Error: {e}")