from duckduckgo_search import DDGS

def get_trending_news(topic: str) -> list[str]:
    with DDGS() as ddgs:
        results = ddgs.text(topic, max_results=5)
        return [res['title'] for res in results]
