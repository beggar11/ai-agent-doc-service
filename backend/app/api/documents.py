from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.document import DocumentCreate, DocumentUpdate, DocumentOut
from app.services import document_service, version_service
from app.vector_store.chroma_store import index_document, remove_document

router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.post("", response_model=DocumentOut)
def create_document(data: DocumentCreate, db: Session = Depends(get_db)):
    doc = document_service.create_document(db, data)
    index_document(doc.id, doc.content)
    return doc


@router.get("", response_model=list[DocumentOut])
def list_documents(db: Session = Depends(get_db)):
    return document_service.list_documents(db)


@router.get("/{doc_id}", response_model=DocumentOut)
def get_document(doc_id: int, db: Session = Depends(get_db)):
    doc = document_service.get_document(db, doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="文档不存在")
    return doc


@router.put("/{doc_id}", response_model=DocumentOut)
def update_document(doc_id: int, data: DocumentUpdate, db: Session = Depends(get_db)):
    doc = document_service.get_document(db, doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="文档不存在")
    if data.content is not None:
        version_service.create_version(db, doc, message=data.message)
    updated = document_service.update_document(db, doc, data)
    if data.content is not None:
        index_document(updated.id, updated.content)
    return updated


@router.delete("/{doc_id}")
def delete_document(doc_id: int, db: Session = Depends(get_db)):
    doc = document_service.get_document(db, doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="文档不存在")
    document_service.delete_document(db, doc)
    remove_document(doc_id)
    return {"detail": "已删除"}
