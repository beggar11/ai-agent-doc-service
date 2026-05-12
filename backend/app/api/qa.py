from fastapi import APIRouter
from pydantic import BaseModel
from app.services.rag_service import rag_ask

router = APIRouter(prefix="/api", tags=["qa"])


class QARequest(BaseModel):
    question: str
    top_k: int = 5


class QAResponse(BaseModel):
    answer: str
    sources: list[dict]


@router.post("/qa")
def ask_question(data: QARequest):
    result = rag_ask(data.question, data.top_k)
    return result
