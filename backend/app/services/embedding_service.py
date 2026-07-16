import numpy as np
from huggingface_hub import InferenceClient
from app.config import HF_TOKEN, EMBEDDING_MODEL


class EmbeddingService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._client = None
        return cls._instance

    @property
    def client(self):
        if self._client is None:
            self._client = InferenceClient(token=HF_TOKEN)
        return self._client

    def embed(self, texts):
        if isinstance(texts, str):
            texts = [texts]
        prefixed = [f"passage: {t}" for t in texts]
        response = self.client.feature_extraction(
            text=prefixed,
            model=EMBEDDING_MODEL
        )
        return np.array(response).tolist()

    def embed_query(self, text):
        prefixed = f"query: {text}"
        response = self.client.feature_extraction(
            text=prefixed,
            model=EMBEDDING_MODEL
        )
        return np.array(response).tolist()
