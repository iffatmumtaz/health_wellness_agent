import streamlit as st
import asyncio
from agent import wellness_agent
from context import UserSessionContext
from agents.run import Runner

st.title("🏋️ Health & Wellness Assistant")

user_input = st.text_input("Type your goal:")
context = UserSessionContext(name="Ali", uid=1)

if st.button("Submit"):
    async def chat():
        output = ""
        async for step in Runner.stream(starting_agent=wellness_agent, input=user_input, context=context):
            output += step.pretty_output + "\n"
        st.write(output)

    asyncio.run(chat())
