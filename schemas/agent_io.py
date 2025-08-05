from pydantic import BaseModel

class TrendingRequest(BaseModel):
    topic: str

class TrendingResponse(BaseModel):
    headlines: list[str]

class FactCheckRequest(BaseModel):
    claim: str

class FactCheckResponse(BaseModel):
    verdict: str
    sources: list[str]

class SummaryRequest(BaseModel):
    article_text: str

class SummaryResponse(BaseModel):
    bullet_points: list[str]
