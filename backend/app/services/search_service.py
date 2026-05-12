from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.document import Document
from app.vector_store.chroma_store import search_similar


def fulltext_search(db: Session, query: str) -> list[Document]:
    """Simple LIKE-based search as FTS5 fallback."""
    like_query = f"%{query}%"
    return (
        db.query(Document)
        .filter(
            Document.title.ilike(like_query) | Document.content.ilike(like_query)
        )
        .order_by(Document.updated_at.desc())
        .all()
    )


def hybrid_search(db: Session, query: str, top_k: int = 10) -> list[dict]:
    """Combine full-text search with vector similarity search."""
    # Full-text results
    fts_docs = fulltext_search(db, query)
    fts_results = {
        doc.id: {"id": doc.id, "title": doc.title, "content": doc.content[:200], "source": "fulltext"}
        for doc in fts_docs
    }

    # Vector results
    vec_results = search_similar(query, top_k=top_k)
    for chunk in vec_results:
        doc_id = int(chunk["doc_id"])
        if doc_id not in fts_results:
            doc = db.query(Document).filter(Document.id == doc_id).first()
            if doc:
                fts_results[doc_id] = {
                    "id": doc.id,
                    "title": doc.title,
                    "content": doc.content[:200],
                    "source": "vector",
                }

    return list(fts_results.values())[:top_k]
