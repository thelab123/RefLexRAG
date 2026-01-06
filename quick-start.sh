#!/bin/bash

# Quick start script for Agentic RAG

set -e

echo "🚀 Agentic RAG - Quick Start"
echo "=============================="
echo ""

# Color output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check if docker is installed
if command -v docker &> /dev/null; then
    echo -e "${BLUE}Option 1: Docker (Recommended)${NC}"
    echo "docker-compose up -d"
    echo ""
fi

echo -e "${BLUE}Option 2: Local Development${NC}"
echo ""
echo "Step 1: Setup"
echo "python setup.py"
echo ""
echo "Step 2: Configure"
echo "1. Edit backend/.env"
echo "2. Add your OpenAI/Anthropic API key"
echo ""
echo "Step 3: Run Backend"
echo "cd backend && python -m uvicorn main:app --reload"
echo ""
echo "Step 4: Run Frontend (in new terminal)"
echo "cd frontend && npm install && npm run dev"
echo ""
echo -e "${GREEN}Then open http://localhost:5173${NC}"
echo ""

echo -e "${BLUE}Option 3: Deploy to Cloud${NC}"
echo "1. Push to GitHub"
echo "2. Connect to Render.com"
echo "3. Set environment variables"
echo "4. Auto-deploy on push"
echo ""

echo "📖 For detailed setup: see SETUP.md"
echo "📚 API documentation: see API.md"
