#  NewsSense – AI News Intelligence Agent

**NewsSense** is a multi-agent system that helps users:
-  Discover trending news using real-time web search
-  Fact-check claims using RAG (Retrieval-Augmented Generation)
-  Summarize long news articles into concise bullet points

---

##  Agent Structure

- **Conversation Agent**  
  Entry point that detects user intent and routes to the correct specialist agent.

- **Trending News Agent**  
  Uses a web search tool (via DuckDuckGo) to return real-time trending headlines.

- **Fact Checker Agent**  
  Uses local RAG (via LangChain + FAISS + Ollama) to verify claims based on a knowledge base of text files.

- **Summarizer Agent**  
  Uses LLM (Ollama) to summarize news articles into 3–5 bullet points.

---

## 🚀 How to Run

Make sure your virtual environment is activated and Ollama is installed and running with `llama3` pulled:

```bash
ollama pull llama3
source venv/bin/activate
python main.py
