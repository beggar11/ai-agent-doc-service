from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.document import VersionOut
from app.services import document_service, version_service

router = APIRouter(prefix="/api/documents", tags=["versions"])


@router.get("/{doc_id}/versions", response_model=list[VersionOut])
def list_versions(doc_id: int, db: Session = Depends(get_db)):
    doc = document_service.get_document(db, doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="文档不存在")
    return version_service.list_versions(db, doc_id)


@router.get("/{doc_id}/versions/{version_id}", response_model=VersionOut)
def get_version(doc_id: int, version_id: int, db: Session = Depends(get_db)):
    doc = document_service.get_document(db, doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="文档不存在")
    version = version_service.get_version(db, doc_id, version_id)
    if not version:
        raise HTTPException(status_code=404, detail="版本不存在")
    return version
