import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.document_processor import process_excel, process_pdf
from app.services.vector_store import VectorStore
from app.models.schemas import UploadResponse
from app.config import UPLOAD_DIR

router = APIRouter()


@router.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
    if not (file.filename.endswith(".xlsx") or file.filename.endswith(".pdf")):
        raise HTTPException(status_code=400, detail="Only .xlsx and .pdf files are supported")

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    if file.filename.endswith(".xlsx"):
        documents = process_excel(file_path, file.filename)
    else:
        documents = process_pdf(file_path, file.filename)

    if not documents:
        raise HTTPException(status_code=400, detail="No content could be extracted from the file")

    vector_store = VectorStore()
    vector_store.add_documents(documents)

    return UploadResponse(
        document_id=documents[0].metadata["document_id"],
        file_name=file.filename,
        chunk_count=len(documents),
        source_type="excel" if file.filename.endswith(".xlsx") else "pdf",
    )
