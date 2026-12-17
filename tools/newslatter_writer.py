from llm.llm import load_llm

llm = load_llm()

def generate_newsletter(summaries):

    articles_text = ""

    for article in summaries:

        articles_text += f"""

            Title:
            {article['title']}

            Summary:
            {article['summary']}

            Link:
            {article['url']}

            -----------------
        """

    prompt = f"""

        You are a professional AI newsletter writer.

        Create a weekly newsletter about latest AI agent news.

        Use these articles:

        {articles_text}

        Newsletter format:

        # Title

        Create an engaging title.

        ## Introduction

        Write a short introduction.

        ## Top AI Agent News

        For each article include:

        - Article title
        - Summary
        - Why it matters
        - Link

        ## Key Takeaways

        Give 3 important points.

        ## Closing

        Write a short professional ending.

        Make it clean Markdown format.

    """

    response = llm.invoke(prompt)

    return response.content