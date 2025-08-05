from schemas.agent_io import SummaryRequest, SummaryResponse
from tools.summarizer_tool import summarize_news

def summarize_news_agent(request: SummaryRequest) -> SummaryResponse:
    return summarize_news(request.article_text)
