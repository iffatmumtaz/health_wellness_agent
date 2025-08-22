

import streamlit as st
from context import UserSessionContext
from agent import health_agent  # tumhara main agent instance
from utils.streaming import run_agent_stream  # stream helper

st.set_page_config(page_title="🧠 Health & Wellness Agent", layout="centered")

st.title("🏋️‍♀️ Health & Wellness Planner Agent")
st.write("Enter your goal below (e.g. *I want to lose 5kg in 2 months*)")

# User input
user_input = st.chat_input("Enter your health goal...")

# Session context (basic example)
user_context = UserSessionContext(name="Iffat", uid=1)

# Chat container
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Handle new message
if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Stream assistant response
            full_response = ""
            for step in run_agent_stream(agent=health_agent, user_input=user_input, context=user_context):
                full_response += step
                st.markdown(full_response + "▌")
                st.session_state.messages.append({"role": "assistant", "content": full_response})
