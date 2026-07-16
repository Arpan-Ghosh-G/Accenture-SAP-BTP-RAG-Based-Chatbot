from pydantic import BaseModel
from typing import List, Optional


class ChatRequest(BaseModel):
    question: str


class SourceInfo(BaseModel):
    file_name: str
    content_preview: str
    source_type: str


class ChatResponse(BaseModel):
    answer: str
    sources: List[SourceInfo]


class UploadResponse(BaseModel):
    document_id: str
    file_name: str
    chunk_count: int
    source_type: str


class DocumentInfo(BaseModel):
    document_id: str
    file_name: str
    source_type: str
    chunk_count: int


class DocumentListResponse(BaseModel):
    documents: List[DocumentInfo]


class DeleteResponse(BaseModel):
    message: str
    document_id: str
