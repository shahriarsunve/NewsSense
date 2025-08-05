from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama
from langchain_community.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
import os

from schemas.agent_io import FactCheckResponse


DATA_DIR = "rag_data"
os.makedirs(DATA_DIR, exist_ok=True)

sample_path = os.path.join(DATA_DIR, "sample_claims.txt")
if not os.path.exists(sample_path):
    with open(sample_path, "w") as f:
        f.write("Apple has not acquired OpenAI. Microsoft is one of the major investors in OpenAI.\n")
        f.write("Meta launched Llama 3 in 2024.\n")
        f.write("Elon Musk's Grok is a competitor to ChatGPT.\n")


loader = TextLoader(sample_path)
documents = loader.load()

splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
split_docs = splitter.split_documents(documents)


embedding = HuggingFaceEmbeddings()
db = FAISS.from_documents(split_docs, embedding)


llm = Ollama(model="llama3")
qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=db.as_retriever())

def fact_check_claim(claim: str) -> FactCheckResponse:
    answer = qa_chain.run(claim)
    sources = ["Local RAG knowledge base: sample_claims.txt"]
    return FactCheckResponse(verdict=answer, sources=sources)
