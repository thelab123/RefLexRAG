# Development Notes

## Project Structure

```
agentic-rag/
├── backend/                    # FastAPI server
│   ├── main.py                # API endpoints
│   ├── config.py              # Configuration
│   ├── pdf_processor.py       # PDF handling
│   ├── vector_store.py        # Vector DB (Chroma)
│   ├── reflection_agent.py    # Reflection loop
│   ├── citation_extractor.py  # Citations
│   ├── models.py              # Pydantic models
│   ├── requirements.txt       # Dependencies
│   ├── .env.example           # Config template
│   ├── Dockerfile             # Container
│   └── .gitignore
│
├── frontend/                   # React + Vite app
│   ├── src/
│   │   ├── App.tsx           # Main component
│   │   ├── main.tsx          # Entry point
│   │   ├── api.ts            # API client
│   │   ├── store.ts          # Zustand state
│   │   ├── index.css         # Tailwind
│   │   └── components/
│   │       ├── PDFUploader.tsx
│   │       └── Chat.tsx
│   ├── package.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   ├── Dockerfile
│   ├── nginx.conf
│   └── .gitignore
│
├── docker-compose.yml        # Local deployment
├── render.yaml               # Cloud deployment
├── setup.py                  # Quick setup
├── deploy.sh                 # Deployment script
├── quick-start.sh            # Quick start
├── README.md                 # Overview
├── SETUP.md                  # Detailed setup
├── API.md                    # API reference
├── DEV.md                    # Development
└── package.json              # Root scripts
```

## Key Technologies

### Core
- **FastAPI** - Modern Python web framework
- **React 18** - UI library
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling

### RAG
- **LangChain** - LLM orchestration
- **Chroma** - Vector database
- **OpenAI/Anthropic** - LLM providers
- **PyPDF** - PDF processing

### Deployment
- **Docker** - Containerization
- **Uvicorn** - ASGI server
- **Nginx** - Reverse proxy
- **Vite** - Build tool

## Development Workflow

### 1. Backend Development
```bash
cd backend
python -m uvicorn main:app --reload
```
- Auto-reloads on code changes
- API docs at http://localhost:8000/docs
- Swagger UI for testing

### 2. Frontend Development
```bash
cd frontend
npm run dev
```
- Hot module replacement (HMR)
- Open http://localhost:5173
- Auto-refresh on save

### 3. Testing API
```bash
# Using curl
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"query": "Your question"}'

# Or use Swagger UI
open http://localhost:8000/docs
```

## Configuration

### Backend (.env)
- `LLM_PROVIDER`: openai or anthropic
- `*_API_KEY`: Authentication keys
- `CHUNK_SIZE`: PDF chunk size (tokens)
- `MAX_REFLECTION_ITERATIONS`: Refinement loops
- `QUALITY_THRESHOLD`: Answer quality cutoff

### Frontend (.env)
- `VITE_API_URL`: Backend API URL

## Database

### Chroma Vector Store
- Persistent at `backend/chroma_db/`
- Auto-creates on first run
- Document metadata stored with embeddings
- Automatic cleanup on delete

## Key Implementation Details

### Reflection Loop
1. Generate initial answer
2. Evaluate quality (grounding, completeness, clarity)
3. If quality < threshold, refine
4. Return with citations

### Citation Extraction
- Extracts relevant document chunks
- Includes source and page number
- Filters for actual mentions in answer
- Deduplicates similar citations

### Error Handling
- Frontend: User-friendly error messages
- Backend: Detailed error responses
- Graceful fallbacks (e.g., if reflection fails)

## Performance Optimization

### Backend
- Lazy load heavy dependencies
- Cache embeddings
- Batch processing for uploads
- Connection pooling for vector DB

### Frontend
- Code splitting with Vite
- Tree shaking unused code
- Lazy load components
- Debounce chat input

## Security Considerations

### Authentication
- Currently open API (for development)
- In production: Add JWT or API keys
- Use HTTPS for all endpoints

### Data Privacy
- Store API keys in .env (not in code)
- Don't log sensitive data
- Clear PDFs when deleted

### Input Validation
- Validate file types (PDF only)
- Check file size limits
- Sanitize user queries

## Debugging

### Backend Logs
```bash
# View backend logs
docker-compose logs -f backend

# Enable debug logging
export DEBUG=1
python -m uvicorn main:app --reload
```

### Frontend Debugging
- Chrome DevTools (F12)
- Zustand DevTools extension
- Network tab for API calls

### Common Issues

**Issue**: "Maximum 3 documents allowed"
- Solution: Delete old documents before uploading

**Issue**: "No search results"
- Solution: Check document was uploaded (GET /documents)

**Issue**: "CORS errors"
- Solution: Ensure frontend URL matches VITE_API_URL

## Contributing

1. Create feature branch
2. Make changes
3. Test locally
4. Submit PR

## Performance Metrics

Typical response times:
- PDF upload: 1-2 seconds (depending on size)
- Search query: 50-100ms
- Initial answer: 1-2 seconds
- Reflection loop: 2-5 seconds
- Total Q&A: 3-8 seconds

## Next Steps

1. Set up local development
2. Test with sample PDFs
3. Configure API keys
4. Deploy to Render
5. Share with users

## Support

- Documentation: SETUP.md
- API Reference: API.md
- Issues: GitHub Issues
- Discussions: GitHub Discussions
