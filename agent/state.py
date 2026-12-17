from typing import TypedDict, List

class NewsletterState(TypedDict):

    goal: str
    articles: List[dict]
    summaries: List[dict]
    newsletter: str
    review: str
    score: int
    mode: str
    output_files: dict
