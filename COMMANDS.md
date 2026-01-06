#!/bin/bash

# Agentic RAG - Common Commands & Recipes

# ============================================
# SETUP & INSTALLATION
# ============================================

# Quick setup (one command)
python setup.py

# Manual backend setup
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys

# Manual frontend setup
cd frontend
npm install
cp .env.example .env

# ============================================
# RUNNING LOCALLY
# ============================================

# Option 1: Docker Compose (Easiest)
docker-compose up -d          # Start all services
docker-compose down           # Stop services
docker-compose logs -f        # View logs
docker-compose logs -f backend  # View backend logs only

# Option 2: Separate terminals
# Terminal 1 - Backend
cd backend
python -m uvicorn main:app --reload
# Open http://localhost:8000/docs for API docs

# Terminal 2 - Frontend
cd frontend
npm run dev
# Open http://localhost:5173

# ============================================
# TESTING
# ============================================

# Test API health
curl http://localhost:8000/health

# Upload a PDF
curl -X POST "http://localhost:8000/upload" \
  -F "file=@document.pdf"

# List documents
curl "http://localhost:8000/documents"

# Ask a question
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the main topic?",
    "session_id": "test-session"
  }'

# View API documentation
open http://localhost:8000/docs  # Swagger UI
open http://localhost:8000/redoc # ReDoc

# ============================================
# DEPLOYMENT
# ============================================

# Check deployment readiness
bash deploy.sh check

# Deploy to Render (after connecting GitHub)
bash deploy.sh render

# Deploy locally with Docker
bash deploy.sh local

# ============================================
# ENVIRONMENT VARIABLES
# ============================================

# Show current backend config
cd backend
grep -E "^[A-Z_]+" .env

# Test LLM provider
export OPENAI_API_KEY=your-key
export LLM_PROVIDER=openai
python -c "from config import settings; print(settings.llm_provider)"

# ============================================
# DEBUGGING
# ============================================

# View backend logs
docker-compose logs -f backend

# View frontend logs
docker-compose logs -f frontend

# SSH into backend container
docker-compose exec backend bash

# Check if ports are in use
lsof -i :8000    # Backend port
lsof -i :5173    # Frontend port
lsof -i :3000    # If using Node directly

# Clear Docker volumes (resets database)
docker-compose down -v

# ============================================
# DATABASE MANAGEMENT
# ============================================

# List all documents
curl "http://localhost:8000/documents" | jq

# Delete a document
curl -X DELETE "http://localhost:8000/documents/{doc_id}"

# Clear all documents (reset database)
rm -rf backend/chroma_db
docker-compose restart backend

# ============================================
# PERFORMANCE MONITORING
# ============================================

# Time a chat request
curl -w "Time: %{time_total}s\n" \
  -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"query": "Your question"}'

# Monitor backend memory/CPU (Linux)
watch -n 1 "docker stats agentic-rag-backend"

# ============================================
# DEVELOPMENT
# ============================================

# Install backend dev dependencies
pip install black flake8 pytest

# Format backend code
black backend/

# Lint backend code
flake8 backend/

# Type check
mypy backend/

# Run tests (if created)
pytest backend/

# ============================================
# BUILD & RELEASE
# ============================================

# Build frontend for production
cd frontend
npm run build
# Output in: frontend/dist/

# Build Docker images
docker build -t agentic-rag-backend ./backend
docker build -t agentic-rag-frontend ./frontend

# Push to registry
docker tag agentic-rag-backend username/agentic-rag-backend:latest
docker push username/agentic-rag-backend:latest

# ============================================
# CLOUD DEPLOYMENT
# ============================================

# Render.com
# 1. Push to GitHub
git push origin main

# 2. Create new service on render.com
# 3. Select repository
# 4. Set environment variables
# 5. Deploy button!

# Replit
# 1. Import from GitHub (or create new)
# 2. Set Secrets (Replit Secrets tab)
# 3. Run!

# AWS Lambda + API Gateway
sam build
sam deploy

# GCP Cloud Run
gcloud builds submit --tag gcr.io/PROJECT_ID/agentic-rag
gcloud run deploy agentic-rag --image gcr.io/PROJECT_ID/agentic-rag

# ============================================
# QUICK COMMANDS
# ============================================

# One-liner to start everything
docker-compose up -d && sleep 2 && open http://localhost:5173

# One-liner to stop everything
docker-compose down

# One-liner to reset (clear all data)
docker-compose down -v && docker-compose up -d

# One-liner to view all logs
docker-compose logs -f

# One-liner to test backend
curl -s http://localhost:8000/health | jq

# ============================================
# TROUBLESHOOTING
# ============================================

# Port already in use?
# Find what's using port 8000
lsof -i :8000
# Kill process
kill -9 PID

# Docker container won't start?
docker-compose logs backend  # See error
docker-compose rm backend    # Remove old container
docker-compose up -d         # Start fresh

# Frontend can't connect to backend?
# Check VITE_API_URL in frontend/.env
# Make sure backend is running
curl http://localhost:8000/health

# PDF won't upload?
# Check file is valid PDF
# Check file size < 25MB
# Check database isn't full

# No search results?
# Make sure documents are uploaded
# Check chroma_db folder exists
# Try different query keywords

# ============================================
# USEFUL LINKS
# ============================================

# Local Development
# http://localhost:5173           - Frontend
# http://localhost:8000           - Backend
# http://localhost:8000/docs      - API docs (Swagger)
# http://localhost:8000/redoc     - API docs (ReDoc)

# Production Docs
# https://fastapi.tiangolo.com    - FastAPI docs
# https://react.dev               - React docs
# https://vite.dev                - Vite docs
# https://docs.render.com         - Render deployment

# ============================================
