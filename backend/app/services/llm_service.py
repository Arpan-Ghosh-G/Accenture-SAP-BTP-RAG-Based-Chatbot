from langchain_openai import ChatOpenAI
from app.config import OPENROUTER_API_KEY, LLM_MODEL


class LLMService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._llm = None
        return cls._instance

    @property
    def llm(self):
        if self._llm is None:
            self._llm = ChatOpenAI(
                model=LLM_MODEL,
                api_key=OPENROUTER_API_KEY,
                base_url="https://openrouter.ai/api/v1",
                temperature=0.3,
            )
        return self._llm

    def invoke(self, messages):
        return self.llm.invoke(messages)
