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

def review_node(state):

    prompt = f"""

        Review this newsletter:

        {state["newsletter"]}

        Give:

        1. Quality score from 1-10
        2. Problems
        3. Suggestions
    """

    response = llm.invoke(prompt)

    state["review"] = response.content

    return state

def output_node(state):

    print("\n📤 Saving newsletter...")

    html = generate_html(state["newsletter"])

    files = save_newsletter(state["newsletter"],html)

    state["output_files"] = files

    send_email_simulation(state["newsletter"])

    return state
