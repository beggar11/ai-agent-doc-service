from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.core.database import get_db
from app.services.search_service import hybrid_search

router = APIRouter(prefix="/api", tags=["search"])


class SearchRequest(BaseModel):
    query: str
    top_k: int = 10


@router.post("/search")
def search(data: SearchRequest, db: Session = Depends(get_db)):
    results = hybrid_search(db, data.query, data.top_k)
    return {"query": data.query, "results": results, "total": len(results)}
