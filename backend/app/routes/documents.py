from fastapi import APIRouter, HTTPException
from app.models.schemas import DocumentListResponse, DocumentInfo, DeleteResponse
from app.services.vector_store import VectorStore

router = APIRouter()


@router.get("/documents", response_model=DocumentListResponse)
async def list_documents():
    vector_store = VectorStore()
    docs = vector_store.get_all_documents()
    return DocumentListResponse(documents=[DocumentInfo(**d) for d in docs])


@router.delete("/documents/{document_id}", response_model=DeleteResponse)
async def delete_document(document_id: str):
    vector_store = VectorStore()
    deleted = vector_store.delete_document(document_id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Document not found")
    return DeleteResponse(message=f"Deleted {deleted} chunks", document_id=document_id)
