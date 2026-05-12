from datetime import datetime
from pydantic import BaseModel


class DocumentCreate(BaseModel):
    title: str
    content: str = ""
    format: str = "markdown"


class DocumentUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
    message: str = ""


class DocumentOut(BaseModel):
    id: int
    title: str
    content: str
    format: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class VersionOut(BaseModel):
    id: int
    document_id: int
    version_number: int
    content: str
    message: str
    created_at: datetime

    class Config:
        from_attributes = True
