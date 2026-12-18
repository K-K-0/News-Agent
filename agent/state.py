from typing import TypedDict, List

class NewsletterState(TypedDict):

    goal: str
    articles: List[dict]
    summaries: List[dict]
    newsletter: str
    review: str
    score: int
    mode: str
    approved: bool
    output_files: dict
    revision_count: int
