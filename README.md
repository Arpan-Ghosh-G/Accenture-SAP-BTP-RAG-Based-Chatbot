# HON Agentic AI - Document Upload RAG Chatbot

A full-stack **Retrieval-Augmented Generation (RAG)** chatbot that lets you upload Excel/PDF documents and ask natural-language questions about their content. The system parses documents, chunks them, generates embeddings via the HuggingFace Inference API, stores them in ChromaDB, and answers questions using an LLM (OpenRouter / OpenAI-compatible).

---

## Architecture

```
[React Frontend :5173]
        |
   fetch() /api/*
        v
[FastAPI Backend :8000]
   |-- POST /api/upload   -> document_processor.py -> vector_store.py (ChromaDB)
   |-- POST /api/chat     -> rag_pipeline.py -> vector_store.py + llm_service.py
   |-- GET  /api/documents -> vector_store.py
   |-- DELETE /api/documents/{id} -> vector_store.py
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python, FastAPI, Uvicorn |
| **Frontend** | React 18, Vite 6 |
| **LLM** | OpenRouter (OpenAI-compatible) via `langchain-openai` `ChatOpenAI` |
| **Embeddings** | HuggingFace Inference API with `BAAI/bge-large-en-v1.5` |
| **Vector Store** | ChromaDB (persistent, SQLite-backed, cosine similarity) |
| **Document Parsing** | `pandas` / `openpyxl` for Excel, `pypdf` for PDF |

---

## Prerequisites

- Python 3.11+
- Node.js 18+
- An [OpenRouter API key](https://openrouter.ai/keys)
- A [HuggingFace access token](https://huggingface.co/settings/tokens)

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-org>/HON-Agentic-AI-Document-Upload-RAG-Chatbot.git
cd HON-Agentic-AI-Document-Upload-RAG-Chatbot
```

### 2. Backend setup

```bash
cd backend
python -m venv venv
.\venv\Scripts\activate     # Windows
source venv/bin/activate    # Linux / macOS
pip install -r requirements.txt
```

Create a `.env` file inside `backend/`:

```env
OPENROUTER_API_KEY=sk-or-v1-your_openrouter_key
LLM_MODEL=poolside/laguna-xs-2.1:free
HF_TOKEN=hf_your_huggingface_token
EMBEDDING_MODEL=BAAI/bge-large-en-v1.5
CHUNK_SIZE=500
CHUNK_OVERLAP=50
TOP_K=5
```

Start the backend server:

```bash
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend setup

Open a new terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend starts on `http://localhost:5173`.

---

## API Endpoints

### `POST /api/upload`
Upload Excel (`.xlsx`) or PDF (`.pdf`) documents.

- **Body**: `multipart/form-data` with field `file`
- **Response**:
```json
{
  "document_id": "uuid-string",
  "file_name": "report.xlsx",
  "chunk_count": 42,
  "source_type": "excel"
}
```

### `POST /api/chat`
Ask a question about uploaded documents.

- **Body**:
```json
{
  "question": "What is the total revenue for Q3?"
}
```
- **Response**:
```json
{
  "answer": "The total revenue for Q3 is $1.2M...",
  "sources": [
    {
      "file_name": "report.xlsx",
      "source_type": "excel",
      "content_preview": "Q3 Revenue: $1,200,000..."
    }
  ]
}
```

### `GET /api/documents`
List all uploaded documents and their chunk counts.

### `DELETE /api/documents/{document_id}`
Delete an uploaded document and its chunks from the vector store.

---

## Project Structure

```
├── backend/
│   ├── .env                         # API keys & configuration
│   ├── requirements.txt
│   ├── app/
│   │   ├── main.py                  # FastAPI app entry point
│   │   ├── config.py                # Environment config loader
│   │   ├── models/
│   │   │   └── schemas.py           # Pydantic request/response models
│   │   ├── routes/
│   │   │   ├── chat.py              # POST /api/chat
│   │   │   ├── upload.py            # POST /api/upload
│   │   │   └── documents.py         # GET/DELETE /api/documents
│   │   └── services/
│   │       ├── embedding_service.py # HuggingFace Inference API client
│   │       ├── llm_service.py       # OpenRouter / ChatOpenAI client
│   │       ├── vector_store.py      # ChromaDB CRUD operations
│   │       ├── document_processor.py# Excel & PDF parsing + chunking
│   │       └── rag_pipeline.py      # RAG orchestrator
│   ├── chroma_db/                   # Persistent vector store (gitignored)
│   └── uploads/                     # Uploaded files (gitignored)
│
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── main.jsx                 # React entry point
│       ├── App.jsx                  # Root component
│       ├── api.js                   # HTTP client for backend
│       └── components/
│           ├── ChatInterface.jsx    # Chat UI
│           ├── MessageBubble.jsx    # Message with sources
│           ├── DocumentUpload.jsx   # Upload form
│           └── DocumentList.jsx     # Document manager
│
├── .gitignore
└── README.md
```

---

## Features

- **Document Upload**: Supports `.xlsx` and `.pdf` files
- **Intelligent Chunking**: Excel rows extracted individually; PDFs chunked with configurable size/overlap
- **Vector Search**: Cosine similarity search over ChromaDB for relevant context retrieval
- **LLM-Powered Answers**: Context-grounded answers via OpenRouter (any OpenAI-compatible model)
- **Source Attribution**: Each answer includes source document references
- **API-Based Embeddings**: No local model download — embeddings generated via HuggingFace Inference API
- **Singleton Services**: Embedding, LLM, and vector store clients are singletons for efficient resource use
- **Modern UI**: React frontend with real-time chat and document management

---

## Configuration

All configuration is in `backend/.env`:

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENROUTER_API_KEY` | OpenRouter API key | *(required)* |
| `LLM_MODEL` | LLM model ID on OpenRouter | `poolside/laguna-xs-2.1:free` |
| `HF_TOKEN` | HuggingFace access token | *(required)* |
| `EMBEDDING_MODEL` | Embedding model on HuggingFace | `BAAI/bge-large-en-v1.5` |
| `CHUNK_SIZE` | PDF chunk size (characters) | `500` |
| `CHUNK_OVERLAP` | PDF chunk overlap (characters) | `50` |
| `TOP_K` | Number of chunks to retrieve | `5` |

<img width="1600" height="810" alt="image" src="https://github.com/user-attachments/assets/7f72e227-8f76-4648-a56b-3f9fefec3646" />


---

## Security

- **Never commit** your `.env` file — it is already gitignored
- The standalone test script `backend/embedding_model.py` (if present) contains hardcoded tokens — **delete it** or remove the token before committing
- All API keys and tokens are loaded from environment variables at runtime
