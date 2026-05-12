from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.version import DocumentVersion
from app.models.document import Document


def create_version(db: Session, doc: Document, message: str = "") -> DocumentVersion:
    max_num = db.query(func.max(DocumentVersion.version_number)).filter(
        DocumentVersion.document_id == doc.id
    ).scalar() or 0

    version = DocumentVersion(
        document_id=doc.id,
        version_number=max_num + 1,
        content=doc.content,
        message=message,
    )
    db.add(version)
    db.commit()
    db.refresh(version)
    return version


def list_versions(db: Session, doc_id: int) -> list[DocumentVersion]:
    return (
        db.query(DocumentVersion)
        .filter(DocumentVersion.document_id == doc_id)
        .order_by(DocumentVersion.version_number.desc())
        .all()
    )


def get_version(db: Session, doc_id: int, version_id: int) -> DocumentVersion | None:
    return (
        db.query(DocumentVersion)
        .filter(
            DocumentVersion.document_id == doc_id,
            DocumentVersion.id == version_id,
        )
        .first()
    )
