# Agentic RAG - Detailed Architecture & Setup Guide

## Project Overview

A production-ready web application for PDF-based Q&A with reflection architecture. Features include:

- **User Upload**: 3 PDF documents maximum
- **Vector Search**: Semantic search using Chroma + OpenAI/Claude embeddings
- **Reflection Loop**: Self-evaluating agentic architecture for answer quality
- **Citations**: All answers grounded in source documents with page numbers
- **Web Interface**: Modern React UI with Vite
- **Deployment Ready**: Docker, Render, Replit support

## Architecture

### Backend (`backend/`)

```
backend/
├── main.py                 # FastAPI application
├── config.py              # Configuration management
├── pdf_processor.py       # PDF loading and chunking
├── vector_store.py        # Chroma integration
├── reflection_agent.py    # Agentic reflection loop
├── citation_extractor.py  # Citation generation
├── models.py              # Pydantic models
├── requirements.txt       # Python dependencies
├── .env.example           # Environment template
└── Dockerfile             # Container configuration
```

**Key Features:**
- **PDF Processing**: Recursive text splitting with overlap
- **Embeddings**: Support for OpenAI and Claude embeddings
- **Vector Store**: Chroma with persistent storage
- **Reflection**: 2-iteration refinement with quality evaluation
- **API**: RESTful endpoints for upload, chat, document management

### Frontend (`frontend/`)

```
frontend/
├── src/
│   ├── App.tsx            # Main application
│   ├── main.tsx           # Entry point
│   ├── api.ts             # API client
│   ├── store.ts           # Zustand state management
│   ├── index.css          # Tailwind styles
│   └── components/
│       ├── PDFUploader.tsx # Upload interface
│       └── Chat.tsx        # Chat components
├── package.json           # Dependencies
├── vite.config.ts         # Vite configuration
├── tailwind.config.js     # Tailwind configuration
├── Dockerfile             # Container configuration
└── nginx.conf             # Production server config
```

**Key Features:**
- **Drag-and-Drop**: PDF upload with validation
- **Document Management**: List and delete documents
- **Chat Interface**: Message history with citations
- **Responsive Design**: Works on desktop and mobile
- **Error Handling**: User-friendly error messages

## API Endpoints

### Health Check
```
GET /health
Response: { "status": "healthy", "timestamp": "..." }
```

### Upload PDF
```
POST /upload
Body: multipart/form-data (file: PDF)
Response: {
  "doc_id": "...",
  "filename": "document.pdf",
  "chunks": 42,
  "status": "success"
}
```

### List Documents
```
GET /documents
Response: [{
  "doc_id": "...",
  "filename": "document.pdf",
  "chunks": 42,
  "uploaded_at": "2024-01-15T10:30:00"
}]
```

### Delete Document
```
DELETE /documents/{doc_id}
Response: { "status": "deleted", "doc_id": "..." }
```

### Chat (Q&A)
```
POST /chat
Body: {
  "query": "What is mentioned about...",
  "session_id": "optional_session_id"
}
Response: {
  "answer": "Based on the documents...",
  "citations": [
    {
      "source": "document.pdf",
      "page": 5,
      "text": "..."
    }
  ],
  "confidence": 0.85,
  "reflection_used": true,
  "session_id": "..."
}
```

## Reflection Architecture

The system uses a 2-iteration reflection loop:

```
1. GENERATION
   - Retrieve top-5 relevant document chunks
   - Generate answer using LLM

2. EVALUATION
   - Score answer on: grounding, completeness, clarity
   - Quality score (0-100)

3. DECISION
   - If quality >= 70%: return answer
   - If quality < 70%: proceed to refinement

4. REFINEMENT (if needed)
   - Identify quality gaps
   - Re-generate or re-retrieve
   - Return improved answer
```

Quality Metrics:
- **Grounded**: Answer references context
- **Complete**: Addresses full question
- **Clarity**: Easy to understand
- **Confidence**: 0-1 score from LLM

## Environment Setup

### Backend Configuration

Create `backend/.env`:

```bash
# LLM Provider (openai or anthropic)
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Application
MAX_PDFS=3
CHROMA_PERSIST_DIR=./chroma_db
CHUNK_SIZE=1000
CHUNK_OVERLAP=200

# Reflection
REFLECTION_ENABLED=true
MAX_REFLECTION_ITERATIONS=2
QUALITY_THRESHOLD=0.7

# Server
HOST=0.0.0.0
PORT=8000
ENVIRONMENT=development
```

### Frontend Configuration

Create `frontend/.env`:

```bash
VITE_API_URL=http://localhost:8000
```

## Local Development

### Quick Start

1. **Setup**
   ```bash
   python setup.py
   ```

2. **Backend**
   ```bash
   cd backend
   python -m uvicorn main:app --reload
   ```
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs

3. **Frontend**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
   - UI: http://localhost:5173

### Manual Setup

**Backend:**
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python -m uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

## Docker Deployment

### Local Docker Compose

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Stop
docker-compose down
```

Services will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Dockerfile Details

**Backend Dockerfile:**
- Python 3.11 slim base
- Installs dependencies
- Exposes port 8000
- Runs Uvicorn

**Frontend Dockerfile:**
- Node 20 Alpine builder (multi-stage)
- Builds React app
- Serves with Nginx
- Exposes port 80

## Cloud Deployment

### Render.com (Recommended)

1. **Prepare**
   ```bash
   git push origin main
   ```

2. **Connect to Render**
   - Sign up at render.com
   - Connect GitHub repository
   - Render reads `render.yaml` automatically

3. **Configure Services**
   - Backend: Python, Uvicorn
   - Frontend: Node, Static site

4. **Set Environment Variables**
   - In Render Dashboard → Environment
   - Add: OPENAI_API_KEY, ANTHROPIC_API_KEY, LLM_PROVIDER

5. **Auto-Deploy**
   - Each push to main triggers deployment

### Replit

1. **Fork to Replit** (or import from GitHub)

2. **Create `.replit`** (if not present):
   ```bash
   run = "python backend/main.py"
   ```

3. **Add Secrets** (Replit Secrets tab):
   - OPENAI_API_KEY
   - ANTHROPIC_API_KEY
   - LLM_PROVIDER

4. **Run** - Click play button

### AWS / GCP / Azure

Use Docker image with:
```bash
docker build -t agentic-rag .
docker push your-registry/agentic-rag
```

Deploy to:
- **AWS**: ECS, Lambda (with API Gateway)
- **GCP**: Cloud Run
- **Azure**: Container Instances

## Key Technologies

### Backend
- **Framework**: FastAPI
- **LLM Integration**: LangChain
- **Vector DB**: Chroma
- **Embeddings**: OpenAI / Claude
- **PDF Processing**: PyPDF
- **Server**: Uvicorn

### Frontend
- **Framework**: React 18
- **Build**: Vite
- **Styling**: Tailwind CSS
- **State**: Zustand
- **HTTP**: Axios
- **Icons**: React Icons

## Performance Considerations

### Chunking Strategy
- Chunk size: 1000 tokens (configurable)
- Overlap: 200 tokens (prevents mid-sentence splits)
- Recursive splitting (respects document structure)

### Retrieval
- Top-5 most relevant chunks
- Cosine similarity for matching
- ~50-100ms per search

### Generation
- GPT-4 with temperature 0.2 (factual)
- ~1-3 seconds per answer
- Claude 3 Sonnet optional

### Reflection
- 2 iterations maximum (configurable)
- ~2-5 seconds per reflection loop
- Quality threshold: 70% (configurable)

## Troubleshooting

### PDF Upload Issues
- Check file size (< 25MB recommended)
- Ensure PDF is not encrypted
- Verify MAX_PDFS limit

### No Search Results
- Check Chroma database existence
- Verify documents are chunked
- Try different keywords

### Low Confidence Scores
- Add more documents
- Improve document quality
- Adjust CHUNK_SIZE

### API Errors
- Check `.env` API keys are valid
- Verify API rate limits not exceeded
- Check error logs: `docker-compose logs backend`

## Future Enhancements

- [ ] Multi-language support
- [ ] Custom embedding models
- [ ] Fine-tuned reflection strategies
- [ ] Document summarization
- [ ] Export chat history
- [ ] Advanced search filters
- [ ] User authentication
- [ ] Rate limiting
- [ ] Usage analytics

## License

MIT

## Support

For issues, questions, or contributions:
1. Check README.md and architecture docs
2. Review error logs
3. Test with sample PDF
4. Check API response format
