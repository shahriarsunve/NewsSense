from schemas.agent_io import TrendingRequest, TrendingResponse
from tools.web_search_tool import get_trending_news

def get_trending_news_agent(request: TrendingRequest) -> TrendingResponse:
    headlines = get_trending_news(request.topic)
    return TrendingResponse(headlines=headlines)
