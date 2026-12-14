# AI Research Assistant

An AI-powered document question-answering system built using Retrieval-Augmented Generation (RAG). Upload PDF documents, search their contents using hybrid retrieval, and ask questions using Google's Gemini models.

## Features

- PDF document upload and management.
- Automatic text extraction and chunking.
- Semantic search using Sentence Transformers.
- Vector similarity search using FAISS.
- Keyword search using BM25.
- Hybrid retrieval using Reciprocal Rank Fusion (RRF).
- AI-generated answers using Gemini through LiteLLM.
- Conversational question answering with session history.
- FastAPI endpoints with interactive Swagger documentation.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| PDF Processing | PyPDF |
| Text Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| Keyword Retrieval | BM25 |
| Hybrid Retrieval | Reciprocal Rank Fusion |
| LLM Integration | Gemini, LiteLLM |
| Environment Configuration | Python Dotenv |
| API Documentation | Swagger UI |

## Architecture

1. Upload a PDF document.
2. Extract text from the PDF.
3. Divide the extracted text into smaller chunks.
4. Generate embeddings using Sentence Transformers.
5. Store vectors and document metadata.
6. Retrieve relevant content using BM25 and FAISS.
7. Combine retrieval rankings using Reciprocal Rank Fusion.
8. Send relevant context to Gemini.
9. Generate an answer using the retrieved document content.

## Project Structure

```text
AI-Research_Assistant/
│
├── app/
│   ├── agents/
│   ├── rag/
│   ├── schemas/
│   ├── services/
│   ├── workflows/
│   ├── bm25_search.py
│   ├── chat.py
│   ├── chunker.py
│   ├── conversation.py
│   ├── document.py
│   ├── embedding.py
│   ├── hybrid_search.py
│   ├── llm.py
│   ├── main.py
│   ├── rag.py
│   ├── search.py
│   └── vector_store.py
│
├── documents/
