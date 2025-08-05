import os
import logging
from agents.conversation_agent import route_user_query
from schemas.agent_io import TrendingResponse, SummaryResponse, FactCheckResponse


os.environ["TOKENIZERS_PARALLELISM"] = "false"


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("NewsSense")

def format_response(response):
    if isinstance(response, TrendingResponse):
        return "→ Trending Headlines:\n" + "\n".join(f"- {h}" for h in response.headlines)
    elif isinstance(response, SummaryResponse):
        return "→ Summary:\n" + "\n".join(f"- {bp}" for bp in response.bullet_points)
    elif isinstance(response, FactCheckResponse):
        return f"→ Verdict: {response.verdict}\nSources:\n" + "\n".join(f"- {s}" for s in response.sources)
    else:
        return f"→ {response}"

if __name__ == "__main__":
    print("🧠 Welcome to NewsSense – Your AI News Intelligence Agent")
    while True:
        query = input("\nAsk a question (or 'exit'): ")
        if query.lower().strip() == "exit":
            print("👋 Exiting NewsSense. Stay informed!")
            break
        logger.info("User query received: %s", query)
        response = route_user_query(query)
        print(format_response(response))
