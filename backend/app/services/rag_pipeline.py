from langchain_core.prompts import ChatPromptTemplate
from app.services.vector_store import VectorStore
from app.services.llm_service import LLMService

PROMPT_TEMPLATE = """You are a helpful assistant for SAP support queries.
Use the following context to answer the question. If you cannot find the answer, say so.
Cite the source file name when possible.

Context:
{context}

Question: {question}

Answer:"""


def format_context(results):
    lines = []
    for i in range(len(results["documents"][0])):
        content = results["documents"][0][i]
        meta = results["metadatas"][0][i]
        source = f"[Source: {meta['file_name']} ({meta['source_type']})]"
        lines.append(f"{source}\n{content}\n---")
    return "\n".join(lines)


def format_sources(results):
    sources = []
    for i in range(len(results["documents"][0])):
        content = results["documents"][0][i]
        meta = results["metadatas"][0][i]
        preview = content[:200] + "..." if len(content) > 200 else content
        sources.append(
            {
                "file_name": meta["file_name"],
                "source_type": meta["source_type"],
                "content_preview": preview,
            }
        )
    return sources


def answer_question(question: str):
    vector_store = VectorStore()
    llm_service = LLMService()

    results = vector_store.similarity_search(question)

    if not results or not results["documents"] or not results["documents"][0]:
        return {"answer": "No relevant documents found to answer the question.", "sources": []}

    context = format_context(results)
    sources = format_sources(results)

    prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
    message = prompt.format_messages(context=context, question=question)

    response = llm_service.invoke(message)

    return {"answer": response.content, "sources": sources}
