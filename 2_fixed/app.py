import streamlit as st
from agent import run_agent

st.title("My first AI agent")
goal = st.text_input("Goal", "Find flights from Dubai to Istanbul under 300 dollars, with one bag.")
if st.button("Run"):
    with st.status("Working...", expanded=True):
        answer = run_agent(goal, show=st.text)
    st.markdown(answer.replace("$", "\\$"))
