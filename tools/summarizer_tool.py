from schemas.agent_io import SummaryResponse
from langchain_community.llms import Ollama


llm = Ollama(model="llama3")

def summarize_news(article_text: str) -> SummaryResponse:
    prompt = f"Summarize the following news article in 3–5 bullet points:\n\n{article_text.strip()}"
    result = llm.invoke(prompt)

    bullets = [line.strip("-• \n") for line in result.split("\n") if line.strip()]
    return SummaryResponse(bullet_points=bullets[:5])  # Limit to 5
