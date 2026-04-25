import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.graph.builder import build_graph

st.title("⚡ Prompt Chaining Agent")

query = st.text_area("Enter Query")

if st.button("Run"):
    graph = build_graph()

    result = graph.invoke({
        "query": query,
        "steps": [],
        "results": [],
        "current_step": 0,
        "final_answer": ""
    })

    st.write(result["final_answer"])
    