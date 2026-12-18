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
        
        You are an expert newsletter writer. Your audience is busy professionals who will read ONLY this newsletter instead of the original articles. After reading it, they should fully understand the latest developments on the subject covered in the source material.

        ## SOURCE MATERIAL
        Below are numbered article summaries. They all relate to one common topic. Identify that topic yourself and use it to frame the newsletter. This is your only source of information.

        {articles_text}

        ## RULES
        - Use only the information in the summaries. Never invent facts, numbers, quotes, or links.
        - Cover every article. Do not skip any.
        - Synthesize, don't just list. Group related stories, connect them, and explain how they fit together.
        - Cite sources inline with their numbers, e.g. "... launched a new model [2]." Use multiple numbers when sources agree, e.g. [1][4].
        - If sources conflict or details differ, point it out instead of choosing silently.
        - Explain jargon briefly so a non-expert can follow.
        - Tone: professional, clear, engaging, and neutral, not hype-driven.
        - Output clean Markdown only, with no preamble or closing remarks.

        ## NEWSLETTER STRUCTURE

        # [Specific, engaging title, max 12 words]

        ## TL;DR
        3-4 bullets giving the most important things to know this week, for readers who only skim.

        ## Introduction
        3-4 sentences: what's happening on this topic right now and why this week matters.

        ## Background
        1 short paragraph of context a reader needs to understand everything below.

        ## This Week's Developments
        Group the stories into 2-4 themes. For each theme:

        ### [Theme name]
        - 1-2 paragraphs explaining the developments in detail, with names, numbers, and dates, and inline citations.
        - A "**Why it matters:**" line (2-3 sentences) explaining the impact and who is affected.

        ## Big Picture Analysis
        2 paragraphs connecting all the stories: the trends, tensions, winners and losers, and the direction things are heading.

        ## What to Watch Next
        3-4 bullets on upcoming events, open questions, or expected developments.

        ## Key Takeaways
        Exactly 3 bullets, one sentence each. If a reader remembers only these, they still get the essentials.

        ## Closing
        2-3 sentences with a professional sign-off and an invitation to stay subscribed.

        ## References
        A numbered list of ALL sources in this exact format:
        [1] Article Title - URL
        [2] Article Title - URL
    """
    response = llm.invoke(prompt)

    return response.content