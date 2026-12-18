from tools.search import search_news
from tools.summarizer import summarize_articles
from tools.newsletter_writer import generate_newsletter
from tools.html_generate import generate_html
from tools.save_file import save_newsletter
from tools.email import send_email_simulation
from llm.llm import load_llm

llm = load_llm()


def planning_node(state):

    goal = state["goal"]

    return state

def research_node(state):

    articles = search_news(state["goal"], max_results=7)
    state["articles"] = articles

    return state

def summary_node(state):

    summary = summarize_articles(state["articles"])
    state["summaries"] = summary

    return state

def write_node(state):

    newsletter = generate_newsletter(state["summaries"])
    state["newsletter"] = newsletter

    return state

def output_node(state):

    print("\n📤 Saving newsletter...")

    html = generate_html(state["newsletter"])

    files = save_newsletter(state["newsletter"],html)

    state["output_files"] = files

    send_email_simulation(state["newsletter"])

    return state

import re


def review_node(state):
    print("\n🔍 Reviewing newsletter...")

    prompt = f"""
    
        You are a strict senior newsletter editor. Review the newsletter below. It is meant to replace reading the original articles, so a reader should fully understand the topic from it alone.

        ## NEWSLETTER
        {state["newsletter"]}

        ## EVALUATION CRITERIA
        1. Completeness: Does it cover every source with names, numbers, dates?
        2. Synthesis: Are stories grouped and connected, not just listed?
        3. Clarity: Is it easy to follow for a non-expert, with jargon explained?
        4. Structure: Title, TL;DR, Introduction, Background, themed developments, Big Picture Analysis, What to Watch Next, Key Takeaways, Closing, References?
        5. Citations: Inline [1], [2] and a matching References list?
        6. Tone: Professional, neutral, engaging?
        7. Accuracy: Any vague, unsupported, mixed-up, or outdated details presented as current?

        ## SCORING GUIDE
        - 9-10: Publish as is.
        - 7-8: Good, minor fixes.
        - 5-6: Noticeable gaps.
        - 1-4: Major problems.

        ## OUTPUT FORMAT
        Output exactly this and nothing else:

        SCORE: <single integer from 1 to 10>

        FEEDBACK:
        - Strengths: 1-2 bullets.
        - Issues: specific problems, each naming the section.
        - Fixes: concrete instructions for the writer.
    """

    response = llm.invoke(prompt)
    review = response.content.strip()
    state["review"] = review

    match = re.search(r"SCORE:\s*(\d+)", review)
    score = int(match.group(1)) if match else 5
    state["score"] = max(1, min(score, 10))

    print(review)
    return state


def improve_node(state):
    print("\n✏️ Improving newsletter...")

    sources = "\n\n=====\n\n".join(
        f"[{i}] {s['title']}\nURL: {s['url']}\n{s['summary']}"
        for i, s in enumerate(state["summaries"], start=1)
    )

    prompt = f"""
        
        You are an expert newsletter writer. Revise the newsletter below using the editor's feedback.

        ## CURRENT NEWSLETTER
        {state["newsletter"]}

        ## EDITOR FEEDBACK
        {state["review"]}

        ## SOURCE SUMMARIES
        {sources}

        ## RULES
        - Fix every issue in the feedback and keep what the strengths say works.
        - Use only information from the source summaries. Never invent facts, numbers, quotes, or links.
        - Keep the same structure, inline citations [1], [2], and the full References list.
        - Output only the complete revised newsletter in clean Markdown, with no preamble or comments.
    """

    response = llm.invoke(prompt)

    state["newsletter"] = response.content.strip()
    state["revision_count"] = state.get("revision_count", 0) + 1
    return state

def human_approval_node(state):

    print("\n👤 Human Approval Required")
    print("\nNewsletter Preview:\n")
    print(state["newsletter"])

    answer = input("\nApprove newsletter? (yes/no): ")

    if answer.lower() == "yes":
        state["approved"] = True
    else:
        state["approved"] = False

    return state