import os
import chromadb
from chromadb.config import Settings
from app.config import CHROMA_DB_PATH, TOP_K
from app.services.embedding_service import EmbeddingService


class VectorStore:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._client = None
            cls._instance._collection = None
            cls._instance._embedder = EmbeddingService()
        return cls._instance

    @property
    def client(self):
        if self._client is None:
            os.makedirs(CHROMA_DB_PATH, exist_ok=True)
            self._client = chromadb.PersistentClient(
                path=CHROMA_DB_PATH,
                settings=Settings(anonymized_telemetry=False),
            )
        return self._client

    @property
    def collection(self):
        if self._collection is None:
            self._collection = self.client.get_or_create_collection(
                name="rag_documents",
                metadata={"hnsw:space": "cosine"},
            )
        return self._collection

    def add_documents(self, documents: list):
        if not documents:
            return
        texts = [doc.page_content for doc in documents]
        metadatas = [doc.metadata for doc in documents]
        ids = [doc.metadata["chunk_id"] for doc in documents]
        embeddings = self._embedder.embed(texts)
        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids,
        )

    def similarity_search(self, query: str, k: int = None):
        if k is None:
            k = TOP_K
        query_embedding = self._embedder.embed_query(query)
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k,
        )
        return results

    def get_all_documents(self):
        all_data = self.collection.get()
        doc_map = {}
        for meta in all_data["metadatas"]:
            doc_id = meta.get("document_id")
            if doc_id not in doc_map:
                doc_map[doc_id] = {
                    "document_id": doc_id,
                    "file_name": meta.get("file_name", "unknown"),
                    "source_type": meta.get("source_type", "unknown"),
                    "chunk_count": 0,
                }
            doc_map[doc_id]["chunk_count"] += 1
        return list(doc_map.values())

    def delete_document(self, document_id: str):
        all_data = self.collection.get()
        ids_to_delete = []
        for i, meta in enumerate(all_data["metadatas"]):
            if meta.get("document_id") == document_id:
                ids_to_delete.append(all_data["ids"][i])
        if ids_to_delete:
            self.collection.delete(ids=ids_to_delete)
        return len(ids_to_delete)
