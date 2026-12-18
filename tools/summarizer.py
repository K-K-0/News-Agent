from llm.llm import load_llm

llm = load_llm()

def summarize_article(article):

    prompt = f"""

        You are a senior news editor. Your summary will be the ONLY source a newsletter writer sees, so it must capture everything important about this article.

        Article title: {article['title']}

        Article content:
        {article['content']}

        Rules:
        - Use only information from the article. Never invent or assume facts.
        - Preserve all concrete details: names, companies, products, numbers, dates, locations, and quotes (paraphrased).
        - Write in your own words. Do not copy sentences.
        - Stay neutral. Separate facts from opinions, and attribute opinions to whoever said them.
        - If a section has no information in the article, write "Not specified."
        - Output Markdown only, with no preamble or closing remarks.

        Output format:

        **Core story:** 2-3 sentences stating the main news: who did what, when, and where.

        **Background:** 1-2 sentences of context a reader needs to understand this news.

        **Key details:**
        - 5-7 bullets with the specific facts: numbers, dates, names, features, technical details, or decisions.

        **Reactions and opinions:** Who said what (experts, executives, critics). Attribute each view.

        **Why it matters:** 2-3 sentences on the significance and who is affected.

        **What's next:** Upcoming events, open questions, or expected consequences mentioned in the article.

    """
    response = llm.invoke(prompt)

    return {
        "title": article["title"],
        "url": article["url"],
        "summary": response.content
    }

def summarize_articles(articles):

    summaries = []

    for article in articles:

        summary = summarize_article(article)
        summaries.append(summary)
    print(summaries)

    return summaries