AI Research Assistant
An AI-powered document question-answering system built using Retrieval-Augmented Generation (RAG). Upload PDF documents, search their contents using hybrid retrieval, and ask questions using Google's Gemini models.

Features
PDF document upload and management.
Automatic text extraction and chunking.
Semantic search using Sentence Transformers.
Vector similarity search using FAISS.
Keyword search using BM25.
Hybrid retrieval using Reciprocal Rank Fusion (RRF).
AI-generated answers using Gemini through LiteLLM.
Conversational question answering with session history.
FastAPI endpoints with interactive Swagger documentation.
Technology Stack
Component	Technology
Backend	Python, FastAPI
PDF Processing	PyPDF
Text Embeddings	Sentence Transformers
Vector Database	FAISS
Keyword Retrieval	BM25
Hybrid Retrieval	Reciprocal Rank Fusion
LLM Integration	Gemini, LiteLLM
Environment Configuration	Python Dotenv
API Documentation	Swagger UI
Architecture
Upload a PDF document.
Extract text from the PDF.
Divide the extracted text into smaller chunks.
Generate embeddings using Sentence Transformers.
Store vectors and document metadata.
Retrieve relevant content using BM25 and FAISS.
Combine retrieval rankings using Reciprocal Rank Fusion.
Send relevant context to Gemini.
Generate an answer using the retrieved document content.


Project Structure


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
├── frontend/
├── tests/
├── vector_store/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md

Installation
1. Clone the repository
git clone https://github.com/kutalagaribalaji/AI-Research-Assistant.git
cd AI-Research-Assistant

2. Create a virtual environment
python -m venv venv

3. Activate the virtual environment
Windows PowerShell:

.\venv\Scripts\Activate.ps1

4. Install dependencies
pip install -r requirements.txt

5. Configure Gemini API
Create a .env file in the project root:

GEMINI_API_KEY=your_gemini_api_key

Never commit your .env file or expose your API key.

6. Start the application
python -m uvicorn app.main:app --reload

API Documentation
Once the application is running, open:

Swagger UI: http://127.0.0.1:8000/docs
Health Check: http://127.0.0.1:8000/health
Main Endpoints
Method	Endpoint	Description
POST	/documents/upload	Upload PDF documents
GET	/documents/list	List uploaded documents
DELETE	/documents/{filename}	Delete document from vector store
POST	/search/	Semantic search
POST	/ask/	Conversational RAG question answering
DELETE	/ask/clear/{session_id}	Clear conversation history
POST	/chat/	General Gemini chat
Testing
Run individual test modules:

python -m tests.test_chunker
python -m tests.test_embedding
python -m tests.test_gemini
python -m tests.test_general_gemini

Gemini tests require a valid API key and available API quota.

Current Limitations
Conversation history is stored in memory and resets when the server restarts.
Gemini API usage depends on the available model quota.
The frontend dashboard is not yet implemented.
Document storage and vector indexing are currently local.
Future Improvements
Build an interactive Streamlit or React frontend.
Add persistent conversation storage using SQLite.
Implement document source citations and page references.
Add retrieval reranking.
Add automated API and integration tests.
Deploy the application.
Author
Balaji Kutalagari

GitHub: @kutalagaribalajiAI Research Assistant
An AI-powered document question-answering system built using Retrieval-Augmented Generation (RAG). Upload PDF documents, search their contents using hybrid retrieval, and ask questions using Google's Gemini models.

Features
PDF document upload and management.
Automatic text extraction and chunking.
Semantic search using Sentence Transformers.
Vector similarity search using FAISS.
Keyword search using BM25.
Hybrid retrieval using Reciprocal Rank Fusion (RRF).
AI-generated answers using Gemini through LiteLLM.
Conversational question answering with session history.
FastAPI endpoints with interactive Swagger documentation.
Technology Stack
Component	Technology
Backend	Python, FastAPI
PDF Processing	PyPDF
Text Embeddings	Sentence Transformers
Vector Database	FAISS
Keyword Retrieval	BM25
Hybrid Retrieval	Reciprocal Rank Fusion
LLM Integration	Gemini, LiteLLM
Environment Configuration	Python Dotenv
API Documentation	Swagger UI
Architecture
Upload a PDF document.
Extract text from the PDF.
Divide the extracted text into smaller chunks.
Generate embeddings using Sentence Transformers.
Store vectors and document metadata.
Retrieve relevant content using BM25 and FAISS.
Combine retrieval rankings using Reciprocal Rank Fusion.
Send relevant context to Gemini.
Generate an answer using the retrieved document content.
Project Structure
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
├── frontend/
├── tests/
├── vector_store/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md

Installation
1. Clone the repository
git clone https://github.com/kutalagaribalaji/AI-Research-Assistant.git
cd AI-Research-Assistant

2. Create a virtual environment
python -m venv venv

3. Activate the virtual environment
Windows PowerShell:

.\venv\Scripts\Activate.ps1

4. Install dependencies
pip install -r requirements.txt

5. Configure Gemini API
Create a .env file in the project root:

GEMINI_API_KEY=your_gemini_api_key

Never commit your .env file or expose your API key.

6. Start the application
python -m uvicorn app.main:app --reload

API Documentation
Once the application is running, open:

Swagger UI: http://127.0.0.1:8000/docs
Health Check: http://127.0.0.1:8000/health
Main Endpoints
Method	Endpoint	Description
POST	/documents/upload	Upload PDF documents
GET	/documents/list	List uploaded documents
DELETE	/documents/{filename}	Delete document from vector store
POST	/search/	Semantic search
POST	/ask/	Conversational RAG question answering
DELETE	/ask/clear/{session_id}	Clear conversation history
POST	/chat/	General Gemini chat
Testing
Run individual test modules:

python -m tests.test_chunker
python -m tests.test_embedding
python -m tests.test_gemini
python -m tests.test_general_gemini

Gemini tests require a valid API key and available API quota.

Current Limitations
Conversation history is stored in memory and resets when the server restarts.
Gemini API usage depends on the available model quota.
The frontend dashboard is not yet implemented.
Document storage and vector indexing are currently local.
Future Improvements
Build an interactive Streamlit or React frontend.
Add persistent conversation storage using SQLite.
Implement document source citations and page references.
Add retrieval reranking.
Add automated API and integration tests.
Deploy the application.
Author
Balaji Kutalagari

GitHub: @kutalagaribalaji
