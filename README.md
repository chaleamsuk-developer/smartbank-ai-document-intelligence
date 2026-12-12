# SmartBank AI Document Intelligence

Backend-only AI document intelligence portfolio project built with **Python, FastAPI, LangChain, Google Gemini, ChromaDB, RAG, PDF Processing, OCR, Structured Information Extraction, Pytest, and Docker**.

This project demonstrates how AI can process fictional banking documents, extract structured information, retrieve relevant document content, and generate context-grounded answers using a Large Language Model (LLM).

> **Disclaimer:** All banking content in this repository is fictional. This project is a technical demonstration, not a real banking service or financial/legal advice. Never upload confidential customer or company documents.

---

## Features

- **Document Upload:** Upload PDF, TXT, and Markdown files.
- **PDF Text Extraction:** Extract selectable text from PDF documents using PyMuPDF.
- **OCR Processing:** Use Tesseract OCR as a fallback for scanned PDF pages.
- **Text Chunking:** Split documents into overlapping chunks using LangChain Text Splitters.
- **Gemini Embeddings:** Convert document chunks and user questions into vector embeddings using Google Gemini Embeddings.
- **Vector Database:** Store and persist document vectors, text, and metadata in ChromaDB.
- **Retrieval-Augmented Generation (RAG):** Retrieve relevant document chunks and generate context-grounded answers using Google Gemini.
- **Source References:** Return source filenames, page numbers, text excerpts, and vector distance scores.
- **Structured Information Extraction:** Extract banking-related fields from text using Gemini and validate the output with Pydantic.
- **REST API:** Provide document management, information extraction, and AI chat endpoints through FastAPI.
- **Swagger UI:** Interactive API documentation for testing endpoints.
- **JSON Structured Logging:** Generate structured JSON application logs.
- **Request Logging Middleware:** Record HTTP request information, response status codes, request IDs, and processing duration.
- **Automated Testing:** Use Pytest to test application components and API functionality.
- **Docker Support:** Run the application in a containerized environment.

---

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Backend Framework | FastAPI |
| AI Framework | LangChain |
| LLM Provider | Google Gemini |
| Chat Model | Gemini 3.5 Flash Lite |
| Embedding Model | Gemini Embedding 001 |
| Vector Database | ChromaDB |
| PDF Processing | PyMuPDF |
| OCR | Tesseract OCR, pytesseract, Pillow |
| Data Validation | Pydantic |
| Configuration | Pydantic Settings, python-dotenv |
| Logging | Python Logging, python-json-logger |
| API Documentation | Swagger UI / OpenAPI |
| Testing | Pytest, HTTPX |
| Containerization | Docker, Docker Compose |

---

## Architecture

```text
                 Swagger UI / API Client
                           |
                           v
                      FastAPI
                           |
              +------------+------------+
              |                         |
              v                         v
         Document API                Chat API
              |                         |
              v                         v
       Document Service              RAG Service
              |                         |
       +------+------+          +-------+--------+
       |      |      |          |       |        |
       v      v      v          v       v        v
    PyMuPDF Tesseract LangChain Gemini ChromaDB Gemini
             OCR     Splitter  Embedding Retrieval LLM
       |                         |       |
       +------------+------------+       |
                    |                    |
                    v                    v
              ChromaDB Vector Store <----+
                    |
                    v
              Retrieved Context
                    |
                    v
               Gemini LLM
                    |
                    v
              Answer + Sources


          Information Extraction
                    |
                    v
              Input Text
                    |
                    v
              LangChain Prompt
                    |
                    v
                Gemini LLM
                    |
                    v
             Pydantic Validation
                    |
                    v
             Structured Output


             HTTP Request Logging
                    |
                    v
             Request Middleware
                    |
                    v
           JSON Structured Logs
```

### Main Processing Flow

**1. Document Processing**

```text
Upload Document
      |
      v
Validate File
      |
      v
Extract Text (PDF / TXT / Markdown)
      |
      v
OCR Fallback (Scanned PDF)
      |
      v
Split Text into Chunks
      |
      v
Generate Gemini Embeddings
      |
      v
Store Vectors and Metadata in ChromaDB
```

**2. RAG Question Answering**

```text
User Question
      |
      v
Generate Query Embedding
      |
      v
Similarity Search in ChromaDB
      |
      v
Retrieve Relevant Document Chunks
      |
      v
Build Prompt with Retrieved Context
      |
      v
Send Prompt to Gemini LLM
      |
      v
Generate Context-Grounded Answer
      |
      v
Return Answer + Source References
```

**3. Structured Information Extraction**

```text
Input Text
    |
    v
Build Extraction Prompt
    |
    v
Gemini LLM
    |
    v
Extract Banking Fields
    |
    v
Parse JSON Response
    |
    v
Validate with Pydantic Schema
    |
    v
Return Structured Data
```

---

## Requirements

- Python 3.12 recommended (Python 3.11+).
- Visual Studio Code.
- Google AI Studio API Key.
- Tesseract OCR engine for scanned PDF processing (optional for text-based PDFs).
- Docker Desktop (optional).

### Google Gemini API

Create an API key through Google AI Studio:

https://aistudio.google.com/apikey

The application uses:

- Chat Model: `gemini-3.5-flash-lite`
- Embedding Model: `gemini-embedding-001`

API availability, quotas, and billing depend on your Google AI Studio or Google Cloud account configuration.

---

## Installation and Setup (Windows)

### 1. Clone the Repository

```powershell
git clone https://github.com/chaleamsuk-developer/smartbank-ai-document-intelligence.git

cd smartbank-ai-document-intelligence
```

### 2. Create a Python Virtual Environment

```powershell
py -3.12 -m venv .venv
```

If Python 3.12 is not installed, use Python 3.11:

```powershell
py -3.11 -m venv .venv
```

### 3. Activate the Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 4. Install Dependencies

```powershell
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create your local `.env` file from the example:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure your own Google API key:

```env
GOOGLE_API_KEY=your_google_api_key

CHAT_MODEL=gemini-3.5-flash-lite
EMBEDDING_MODEL=gemini-embedding-001

CHROMA_DIR=./data/chroma_gemini

CHUNK_SIZE=900
CHUNK_OVERLAP=150

OCR_ENABLED=true
OCR_LANGUAGE=eng

MAX_UPLOAD_MB=15
```

**Security Note:**

- Never commit `.env` to GitHub.
- `.gitignore` excludes environment files and application data.
- `.env.example` is provided as a configuration template.
- Never expose your Google API key in source code, logs, or public repositories.

### 6. Optional: Install Tesseract OCR

Tesseract is required for OCR processing of scanned PDF pages.

Install Tesseract OCR for Windows and ensure that `tesseract.exe` is available in your system PATH.

Verify the installation:

```powershell
tesseract --version
```

For Thai OCR, install the Thai language data and update `.env`:

```env
OCR_LANGUAGE=tha+eng
```

### 7. Start the FastAPI Application

```powershell
uvicorn app.main:app --reload
```

Open the following URLs:

| Service | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |
| Health Check | http://127.0.0.1:8000/health |

---

## API Endpoints

Base URL:

```text
http://127.0.0.1:8000/api/v1
```

| Method | Endpoint | Description |
|---|---|---|
| POST | `/documents/upload` | Upload and process a document |
| GET | `/documents` | List indexed documents |
| DELETE | `/documents/{document_id}` | Delete a document and its indexed chunks |
| POST | `/documents/extract` | Extract structured banking information |
| POST | `/chat/ask` | Ask questions using RAG |

Additional endpoint:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check application health |

### 1. Upload a Document

Endpoint:

```http
POST /api/v1/documents/upload
```

Using Swagger UI:

1. Open `/docs`.
2. Expand `POST /api/v1/documents/upload`.
3. Click **Try it out**.
4. Select `sample_documents/personal_loan_policy.txt`.
5. Click **Execute**.

The application processes the uploaded document, splits its text into chunks, generates Gemini embeddings, and stores the resulting vectors and metadata in ChromaDB.

A valid Google API key is required for embedding generation.

### 2. Ask a Question Using RAG

Endpoint:

```http
POST /api/v1/chat/ask
```

Example request:

```json
{
  "question": "What documents are required for a personal loan?",
  "top_k": 4
}
```

Processing flow:

1. Convert the question into a vector embedding.
2. Search ChromaDB for relevant document chunks.
3. Retrieve the most relevant context.
4. Build a prompt containing the retrieved context.
5. Send the prompt to Gemini.
6. Return the generated answer and source references.

The response includes:

- Question
- Generated answer
- Source filename
- Page number
- Text excerpt
- Vector distance
- Model name

The assistant is instructed to answer using the supplied document context and avoid inventing missing banking information.

### 3. Extract Structured Banking Information

Endpoint:

```http
POST /api/v1/documents/extract
```

Example request:

```json
{
  "text": "Document Type: Personal Loan Application. Customer Name: Alex Example. Document Number: APP-2026-00017. Document Date: 2026-02-10. Requested Amount: THB 250,000."
}
```

Processing flow:

1. Receive input text.
2. Build a structured extraction prompt.
3. Send the prompt to Gemini.
4. Receive the extracted information.
5. Validate the JSON response using the Pydantic `BankingExtraction` schema.
6. Return structured information.

Missing information should be represented as `null` rather than guessed.

Always verify extracted information against the original document.

### 4. List Indexed Documents

Endpoint:

```http
GET /api/v1/documents
```

Returns the documents currently represented in the ChromaDB collection.

### 5. Delete an Indexed Document

Endpoint:

```http
DELETE /api/v1/documents/{document_id}
```

Deletes the indexed chunks associated with the specified document ID.

---

## RAG and Vector Database

This project implements a Retrieval-Augmented Generation (RAG) workflow.

### What is RAG?

RAG combines information retrieval with LLM generation.

Instead of asking an LLM to answer a question only from its pretrained knowledge, the application retrieves relevant information from its own document collection and supplies that information as context.

### Embedding

Gemini Embeddings converts text into numerical vectors.

The application generates embeddings for:

- Document chunks during document ingestion.
- User questions during retrieval.

The same embedding model is used for document and query vectors.

### ChromaDB

ChromaDB stores:

- Document vectors.
- Original text chunks.
- Document metadata, such as filename, page number, and document ID.

The vector database is persisted locally:

```text
data/chroma_gemini/
```

### Similarity Search

When a user asks a question, the application searches for the most relevant document chunks.

The `top_k` parameter controls the maximum number of chunks retrieved.

The returned distance is a vector distance score, not an answer accuracy percentage.

### Grounded Answers

The retrieved document chunks are passed to Gemini as context.

The system prompt instructs the model to:

- Answer only from the supplied context.
- Avoid inventing banking fees, interest rates, dates, or eligibility requirements.
- Indicate when supporting information is missing.
- Reference source filenames and page numbers.

---

## Structured Logging

The application implements JSON structured logging to make backend operations easier to monitor and troubleshoot.

### Logging Components

**1. Logging Configuration**

File:

```text
app/core/logging_config.py
```

Configures Python logging with JSON formatting using `python-json-logger`.

**2. Request Logging Middleware**

File:

```text
app/middleware/request_logging.py
```

Captures HTTP request information, including:

- Request ID (UUID).
- HTTP method.
- Request path.
- Response status code.
- Request processing duration.
- Client IP address when available.

The middleware also returns the request ID through the `X-Request-ID` response header.

### Example JSON Log

```json
{
  "asctime": "2026-12-12 23:44:04,456",
  "levelname": "INFO",
  "name": "smartbank.access",
  "message": "HTTP request completed",
  "request_id": "4cded334-0677-4d65-bfca-1c4d9bdd57d8",
  "http_method": "POST",
  "path": "/api/v1/chat/ask",
  "status_code": 200,
  "duration_ms": 1119.16,
  "client_ip": "127.0.0.1"
}
```

This provides a foundation for request monitoring and troubleshooting.

**Security:** Do not log API keys, access tokens, uploaded document contents, customer personal information, or confidential banking data.

---

## Automated Tests

Run the test suite:

```powershell
pytest -q
```

The project includes tests covering application health, document chunking, vector store functionality, and Gemini connectivity and embeddings.

**Note:** Tests that interact with Gemini require a valid `GOOGLE_API_KEY` in `.env` and may consume API quota. Check individual test implementations to identify which tests require external API access.

---

## Docker

Docker can be used to run the application in a containerized environment.

### 1. Configure Environment Variables

Create `.env` before starting the containers:

```powershell
Copy-Item .env.example .env
```

Add your Google API key to `.env`.

### 2. Build and Start Containers

```powershell
docker compose up --build -d
```

### 3. Check Container Status

```powershell
docker compose ps
```

### 4. View Application Logs

```powershell
docker compose logs -f
```

### 5. Open Swagger UI

http://127.0.0.1:8000/docs

### 6. Stop Containers

```powershell
docker compose down
```

The application uses persistent local storage for ChromaDB so indexed vectors can remain available across container restarts.

---

## Project Structure

```text
smartbank-ai-document-intelligence/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── chat.py
│   │   └── documents.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── errors.py
│   │   └── logging_config.py
│   │
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── request_logging.py
│   │
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── vector_store.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── chat.py
│   │   └── extraction.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── document_service.py
│       ├── extraction_service.py
│       └── rag_service.py
│
├── data/
│   └── uploads/
│       └── .gitkeep
│
├── sample_documents/
│   ├── personal_loan_policy.txt
│   └── sample_extraction_text.txt
│
├── tests/
│   ├── test_chunking.py
│   ├── test_gemini_connection.py
│   ├── test_gemini_embedding.py
│   ├── test_health.py
│   └── test_vector_store.py
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

### Folder Responsibilities

| Folder / File | Responsibility |
|---|---|
| `app/api/` | HTTP routes and API endpoints, similar to ASP.NET Core Controllers |
| `app/core/` | Application configuration, shared errors, and logging setup |
| `app/middleware/` | HTTP request/response middleware and request logging |
| `app/repositories/` | Data access layer for ChromaDB |
| `app/schemas/` | Request and response models, similar to DTOs |
| `app/services/` | Business logic for document processing, extraction, and RAG |
| `data/uploads/` | Temporary uploaded documents; ignored by Git |
| `data/chroma_gemini/` | Persistent ChromaDB vector storage; ignored by Git |
| `sample_documents/` | Fictional sample documents for demonstration |
| `tests/` | Automated test cases |
| `app/main.py` | FastAPI application entry point |

---

## Interview Talking Points

Topics to prepare when presenting this project:

1. **PDF Processing:** What is the difference between extracting selectable PDF text and OCR?
2. **OCR:** How does Tesseract process scanned PDF pages?
3. **Chunking:** Why split documents into chunks? What is the purpose of chunk overlap?
4. **Embeddings:** How does Gemini convert text into numerical vectors?
5. **Vector Search:** How does ChromaDB retrieve relevant document chunks?
6. **RAG:** How does retrieved context help an LLM generate grounded answers?
7. **LangChain:** What components are used for prompts, document splitting, embeddings, and vector retrieval?
8. **Source References:** Why return filenames, page numbers, and excerpts?
9. **Hallucination:** How does the application reduce the risk of unsupported answers?
10. **Structured Extraction:** How does Pydantic validate LLM-generated JSON?
11. **Backend Architecture:** What are the responsibilities of API, Service, Repository, and Schema layers?
12. **Logging:** How does middleware capture request IDs, response status codes, and processing duration?
13. **Docker:** How are application configuration and persistent ChromaDB storage handled?
14. **Security:** What additional controls are needed before processing real banking documents?
15. **Evaluation:** How would you measure retrieval quality and answer faithfulness?

---

## Limitations and Future Improvements

This is a portfolio demonstration, not a production-ready banking platform.

Current limitations:

- Authentication and authorization are not implemented.
- Tenant isolation is not implemented.
- Encryption at rest and comprehensive secrets management are not implemented.
- Malware scanning and content-disarm controls are not implemented.
- OCR requires a locally installed Tesseract executable and language data.
- Direct PDF-to-structured-extraction workflow is a future improvement; the current extraction endpoint accepts text.
- Thai OCR and Thai retrieval require further evaluation with representative Thai documents.
- RAG retrieval quality and answer faithfulness have not yet been comprehensively evaluated.

Potential production improvements:

- Implement authentication, role-based access control, and tenant isolation.
- Add encryption at rest and secure document storage.
- Add malware scanning and upload content validation.
- Implement distributed tracing and centralized log management.
- Add rate limiting and API usage monitoring.
- Add Gemini API retry policies and cost monitoring.
- Implement automated RAG evaluation and retrieval quality metrics.
- Add monitoring, alerting, and production deployment pipelines.

Structured JSON logging and HTTP request logging are already implemented as part of the current project.

---

## GitHub Description

Backend-only AI document intelligence application built with Python, FastAPI, LangChain, Google Gemini, ChromaDB, RAG, PDF processing, OCR, structured information extraction, JSON logging, Pytest, and Docker.

---

## Disclaimer

This repository is intended for learning, technical demonstration, and portfolio purposes only.

All sample banking documents and customer information are fictional. The application must not be used to make real financial, credit, or legal decisions.

Never upload confidential customer information, personal data, or proprietary company documents to this demonstration application.