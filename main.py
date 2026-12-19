import os
import streamlit as st

from agent.graph import Agent

st.set_page_config(
    page_title="Newsletter Agent",
    page_icon="📰",
    layout="wide"
)

st.title("📰 Autonomous Newsletter Agent")

st.markdown(
    """
Generate a weekly AI newsletter using an autonomous LangGraph agent.
"""
)

goal = st.text_area(
    "Goal",
    value="Create a weekly newsletter on latest AI agent news and send it to our subscribers.",
    height=120
)

mode = st.radio(
    "Execution Mode",
    options=["auto", "human"],
    horizontal=True,
    format_func=lambda x: "Fully Autonomous" if x == "auto" else "Human-in-the-Loop"
)

run = st.button("🚀 Run Agent", use_container_width=True)

if run:

    with st.spinner("Running Newsletter Agent..."):

        initial_state = {

            "goal": goal,

            "articles": [],

            "summaries": [],

            "newsletter": "",

            "review": "",

            "score": 0,

            "revision_count": 0,

            "mode": mode,

            "approved": False,

            "output_files": {}
        }

        result = Agent.invoke(initial_state)

    st.success("Agent Finished Successfully!")

    st.divider()

    st.subheader("Generated Newsletter")

    st.markdown(result["newsletter"])

    st.divider()

    st.subheader("Reviewer Feedback")

    st.text(result["review"])

    st.divider()

    st.subheader("Output Files")

    st.json(result["output_files"])

    md_path = result["output_files"].get("markdown")

    if md_path and os.path.exists(md_path):

        with open(md_path, "rb") as f:

            st.download_button(

                label="⬇ Download Newsletter (.md)",

                data=f,

                file_name="newsletter.md",

                mime="text/markdown"

            )

    else:

        st.warning("Markdown file not found.")