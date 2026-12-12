# SmartBank AI Document Intelligence

Backend-only AI portfolio project: Python, FastAPI, LangChain, OpenAI LLM, OpenAI Embeddings, ChromaDB, RAG, PDF processing, OCR, structured information extraction, Pytest and Docker.

> All banking content in this repository is fictional. This is a technical demonstration, not a real banking service or financial/legal advice. Never upload confidential customer or company documents.

## Features

- Upload PDF, TXT and Markdown.
- Extract selectable PDF text using PyMuPDF.
- OCR fallback for scanned PDF pages using Tesseract.
- Split documents into overlapping chunks with LangChain.
- Create OpenAI embeddings and persist vectors in ChromaDB.
- Retrieve relevant chunks and generate grounded answers with an OpenAI chat model.
- Return source filename, page, excerpt and vector distance.
- Extract structured banking fields from text with an LLM and Pydantic validation.
- Swagger UI, tests and Docker support.

## Architecture

```text
Swagger UI / API Client
          |
          v
       FastAPI
          |
     +----+-------------------+
     |                        |
     v                        v
Document API                Chat API
     |                        |
     v                        v
Document Service           RAG Service
     |                        |
     +--> PyMuPDF             +--> Embedding
     +--> Tesseract OCR       +--> ChromaDB Retrieval
     +--> LangChain Splitter  +--> Prompt + LLM
     |                        |
     v                        v
ChromaDB Vector Store <--- Answer + Sources

Information Extraction:
Text -> Prompt -> OpenAI LLM -> Pydantic schema
```

## Requirements

- Python 3.11+ (Python 3.12 recommended)
- VS Code
- OpenAI API key with API access and billing configured
- Tesseract OCR engine for scanned PDFs (optional for text-based PDFs)
- Docker Desktop (optional)

## Run locally on Windows

1. Extract ZIP and open `smartbank-ai-document-intelligence` in VS Code.
2. Create a virtual environment:

```powershell
py -3.12 -m venv .venv
```

If Python 3.12 is not installed, use `py -3.11 -m venv .venv`.

3. Activate:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt and run `.venv\Scripts\activate.bat`.

4. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Create `.env`:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set `OPENAI_API_KEY=your_real_key`. Never commit `.env`; `.gitignore` excludes it.

6. Optional OCR setup: install Tesseract OCR for Windows with English language data, add `tesseract.exe` to PATH, then verify:

```powershell
tesseract --version
```

For Thai OCR, install Thai language data and set `OCR_LANGUAGE=tha+eng` in `.env`.

7. Start the API:

```powershell
uvicorn app.main:app --reload
```

Open Swagger: http://127.0.0.1:8000/docs
Health check: http://127.0.0.1:8000/health

## Try in Swagger

### Upload a document

Open `POST /api/v1/documents/upload`, click **Try it out**, choose `sample_documents/personal_loan_policy.txt`, and execute.

The API extracts text, chunks it, creates embeddings and stores vectors in ChromaDB. This requires an OpenAI API key and uses the Embeddings API.

### Ask a RAG question

Open `POST /api/v1/chat/ask` and send:

```json
{
  "question": "What documents are required for a personal loan?",
  "top_k": 4
}
```

The app embeds the question, retrieves relevant chunks and asks the LLM to answer using retrieved context. The response contains source filenames and pages.

### Extract structured fields

Open `POST /api/v1/documents/extract` and send:

```json
{
  "text": "Document Type: Personal Loan Application. Customer Name: Alex Example. Document Number: APP-2026-00017. Document Date: 2026-02-10. Requested Amount: THB 250,000."
}
```

The LLM extracts fields and Pydantic validates the result. Verify extracted data against the original document.

### Other endpoints

- `GET /api/v1/documents` lists indexed documents.
- `DELETE /api/v1/documents/{document_id}` deletes indexed chunks.
- `GET /health` checks the API.

## Tests

```powershell
pytest -q
```

Tests do not call OpenAI.

## Docker

Create `.env` first, then:

```powershell
docker compose up --build -d
docker compose logs -f
```

Open http://127.0.0.1:8000/docs.

Stop:

```powershell
docker compose down
```

The local `data` folder is mounted so ChromaDB persists across restarts.

## Project structure

```text
smartbank-ai-document-intelligence/
├── app/
│   ├── main.py
│   ├── api/
│   │   ├── documents.py
│   │   └── chat.py
│   ├── core/
│   │   ├── config.py
│   │   └── errors.py
│   ├── repositories/
│   │   └── vector_store.py
│   ├── schemas/
│   │   ├── chat.py
│   │   └── extraction.py
│   └── services/
│       ├── document_service.py
│       ├── extraction_service.py
│       └── rag_service.py
├── data/uploads/
├── sample_documents/
├── tests/
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

### Folder responsibilities

- `api/`: HTTP routes, similar to ASP.NET Core Controllers.
- `core/`: environment configuration and shared errors.
- `schemas/`: request/response models, similar to DTOs.
- `services/`: document processing, extraction and RAG business logic.
- `repositories/`: ChromaDB data access, similar to Repository layer.
- `data/uploads/`: uploaded files; ignored by Git.
- `data/chroma/`: persistent vector index; ignored by Git.
- `sample_documents/`: fictional test data.
- `tests/`: automated tests.

## Interview talking points

Be prepared to explain:
1. PDF text extraction versus OCR.
2. Chunking and overlap.
3. Embeddings and vector search.
4. RAG and how retrieved context is used.
5. LangChain components used in this project.
6. Why source references are returned.
7. LLM hallucination and limitations of extraction.
8. How to secure uploaded banking documents.
9. How to evaluate retrieval quality and answer faithfulness.

## Limitations / production improvements

This is a junior-level portfolio starter, not a production banking platform.

- Authentication, authorization, tenant isolation and encryption at rest are not implemented.
- Upload size is limited, but malware scanning and content-disarm controls are not implemented.
- OCR requires a locally installed Tesseract executable and language data.
- Information extraction currently accepts text; direct PDF-to-extraction workflow is a future improvement.
- RAG evaluation, structured logging, tracing, rate limiting, cost monitoring and retry policies should be added before production.
- Thai OCR and Thai retrieval need evaluation with representative Thai documents.

## GitHub description

Backend-only AI document intelligence application using Python, FastAPI, LangChain, OpenAI, ChromaDB, RAG, PDF processing, OCR, structured extraction, Pytest and Docker.
