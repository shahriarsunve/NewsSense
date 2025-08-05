from schemas.agent_io import FactCheckRequest, FactCheckResponse
from tools.rag_tool import fact_check_claim

def check_fact_agent(request: FactCheckRequest) -> FactCheckResponse:
    return fact_check_claim(request.claim)
