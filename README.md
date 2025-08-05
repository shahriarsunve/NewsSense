# NewsSense 🧠

NewsSense is a multi-agent system that helps users:
- Discover trending news
- Fact-check claims
- Summarize long articles

## Structure
- `Conversation Agent`: Routes queries based on intent
- `Trending Agent`: Returns popular headlines
- `Fact Checker Agent`: Uses RAG to verify claims
- `Summarizer Agent`: Converts long articles into bullet points

## How to Run
```bash
python main.py
```

## Simulated Tools
- `web_search_tool.py`: Returns dummy trending headlines
- `rag_tool.py`: Simulates claim verification
- `summarizer_tool.py`: Creates bullet summaries

## Dependencies
- `pydantic`
- `logfire`
