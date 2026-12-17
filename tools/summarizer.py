from llm.llm import load_llm

llm = load_llm()

def summarize_article(article):

    prompt = f"""

        You are an AI news editor.

        Summarize this AI news article.

        Article Title:
        {article['title']}

        Content:
        {article['content']}

        Create a concise summary with:

        1. What happened?
        2. Why is it important?
        3. Impact on AI industry

        Keep it under 120 words.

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

    return summaries