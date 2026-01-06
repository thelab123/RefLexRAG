#!/bin/bash

# Agentic RAG Deployment Script
# Supports multiple cloud platforms

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Check environment
check_env() {
    if [ ! -f "backend/.env" ]; then
        print_error "Backend .env file not found. Please copy backend/.env.example to backend/.env and set your API keys."
        exit 1
    fi
    
    if [ ! -f "frontend/.env" ]; then
        print_info "Frontend .env not found. Creating from example..."
        cp frontend/.env.example frontend/.env
    fi
    
    print_success "Environment files found"
}

# Deploy to Render
deploy_render() {
    print_info "Preparing for Render deployment..."
    
    if [ ! -f "render.yaml" ]; then
        print_error "render.yaml not found"
        exit 1
    fi
    
    print_info "To deploy to Render:"
    echo "1. Push to GitHub: git push origin main"
    echo "2. Go to https://dashboard.render.com"
    echo "3. Connect your GitHub repository"
    echo "4. Render will auto-deploy based on render.yaml"
}

# Deploy to Replit
deploy_replit() {
    print_info "Replit deployment uses .replit and pyproject.toml"
    echo "Push your code to Replit and it will auto-configure"
}

# Deploy with Docker Compose locally
deploy_local() {
    print_info "Starting local Docker deployment..."
    
    check_env
    
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed"
        exit 1
    fi
    
    docker-compose up -d
    
    print_success "Services started!"
    echo "Frontend: http://localhost:5173"
    echo "Backend: http://localhost:8000"
    echo "API Docs: http://localhost:8000/docs"
}

# Show usage
show_usage() {
    echo "Usage: $0 [local|render|replit|check]"
    echo ""
    echo "Commands:"
    echo "  local     Deploy locally with Docker Compose"
    echo "  render    Prepare for Render deployment"
    echo "  replit    Deploy to Replit"
    echo "  check     Check environment and dependencies"
}

# Main
if [ $# -eq 0 ]; then
    show_usage
    exit 0
fi

case "$1" in
    local)
        deploy_local
        ;;
    render)
        deploy_render
        ;;
    replit)
        deploy_replit
        ;;
    check)
        check_env
        print_success "All checks passed!"
        ;;
    *)
        print_error "Unknown command: $1"
        show_usage
        exit 1
        ;;
esac
