from fastapi import APIRouter
from pydantic import BaseModel
from app.services.generation_service import generate_document

router = APIRouter(prefix="/api", tags=["generate"])


class GenerateRequest(BaseModel):
    topic: str
    format: str = "markdown"


@router.post("/generate")
def generate(data: GenerateRequest):
    result = generate_document(data.topic, data.format)
    return result
