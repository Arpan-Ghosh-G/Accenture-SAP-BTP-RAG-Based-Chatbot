import uuid
import pandas as pd
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config import CHUNK_SIZE, CHUNK_OVERLAP


def process_excel(file_path: str, file_name: str) -> list:
    df = pd.read_excel(file_path)
    documents = []
    doc_id = str(uuid.uuid4())
    for idx, row in df.iterrows():
        row_dict = row.dropna().to_dict()
        text_parts = [f"{k}: {v}" for k, v in row_dict.items()]
        page_content = " | ".join(text_parts)
        chunk_id = f"{doc_id}_row_{idx}"
        doc = Document(
            page_content=page_content,
            metadata={
                "document_id": doc_id,
                "chunk_id": chunk_id,
                "file_name": file_name,
                "source_type": "excel",
                "row_index": idx,
            },
        )
        documents.append(doc)
    return documents


def process_pdf(file_path: str, file_name: str) -> list:
    loader = PyPDFLoader(file_path)
    pages = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ".", " ", ""],
    )
    chunks = text_splitter.split_documents(pages)
    doc_id = str(uuid.uuid4())
    for i, chunk in enumerate(chunks):
        chunk.metadata.update(
            {
                "document_id": doc_id,
                "chunk_id": f"{doc_id}_chunk_{i}",
                "file_name": file_name,
                "source_type": "pdf",
                "chunk_index": i,
            }
        )
    return chunks
