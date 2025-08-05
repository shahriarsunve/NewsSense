from agents.trending_agent import get_trending_news_agent
from agents.fact_checker_agent import check_fact_agent
from agents.summarizer_agent import summarize_news_agent
from schemas.agent_io import TrendingRequest, FactCheckRequest, SummaryRequest
import logfire
logfire.configure(send_to_logfire=False)




def route_user_query(query: str):
    query = query.lower()
    logfire.log("info", "User query received: {query}", {"query": query})
    if "trending" in query:
        topic = query.split("in")[-1].strip()
        request = TrendingRequest(topic=topic)
        return get_trending_news_agent(request)
    elif "is" in query or "did" in query:
        request = FactCheckRequest(claim=query)
        return check_fact_agent(request)
    elif "summarize" in query:
        article = query.replace("summarize", "").strip()
        request = SummaryRequest(article_text=article)
        return summarize_news_agent(request)
    else:
        return "Sorry, I couldn't understand your request."
