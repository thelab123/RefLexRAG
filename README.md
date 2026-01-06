# Agentic RAG with Reflection Architecture

A web-deployed Q&A system using Retrieval-Augmented Generation with self-reflection for high-quality grounded answers. Users can upload up to 3 PDFs and ask questions with citations to source documents.

## Features

- **PDF Upload**: Support for up to 3 PDF documents
- **Reflection Architecture**: Self-evaluating agentic loop for answer quality
- **Citations**: All answers are grounded with source references
- **Vector Search**: Fast semantic search using Chroma vector database
- **Chat History**: Persistent conversation tracking
- **Web Interface**: Modern React UI with Vite

## Architecture

### Frontend
- React 18 + Vite + TypeScript
- Tailwind CSS for styling
- PDF upload with drag-and-drop
- Real-time chat interface with citations

### Backend
- FastAPI with async support
- LangChain for RAG orchestration
- Chroma for vector storage
- OpenAI/Claude for embeddings and generation
- Reflection loop for answer quality validation

### Reflection Loop
1. **Query Processing**: Convert user question to embedding
2. **Retrieval**: Find relevant document chunks
3. **Generation**: Generate initial answer from context
4. **Evaluation**: Self-assess answer quality and grounding
5. **Reflection**: If quality is low, refine answer or retry retrieval
6. **Response**: Return final answer with citations

## Setup

### Backend
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Add your LLM API keys (OpenAI/Anthropic)
python -m uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Docker Deployment
```bash
docker-compose up -d
```

## Environment Variables

Create `.env` file in backend:
```
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
LLM_PROVIDER=openai # or anthropic
CHROMA_PERSIST_DIR=./chroma_db
MAX_PDFS=3
```

## API Endpoints

- `POST /upload` - Upload PDF documents
- `POST /chat` - Submit question and get answer with citations
- `GET /documents` - List uploaded documents
- `DELETE /documents/{doc_id}` - Delete a document

## Deployment

Ready for deployment on:
- Render (with auto-deploy from Git)
- Replit
- AWS Lambda + API Gateway
- GCP Cloud Run
- Azure Container Instances

## License

MIT
