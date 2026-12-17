from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv


client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_ai_news(query: str, max_results=7):

   
    response = client.search(

        query=query,
        search_depth="advanced",
        max_results=max_results

    )

    articles = []

    for item in response["results"]:

        articles.append({

            "title": item["title"],

            "url": item["url"],

            "content": item["content"]

        })

    return articles


