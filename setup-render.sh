#!/bin/bash

# Setup for Render.com deployment
# This script prepares render.yaml and GitHub integration

echo "🚀 Preparing for Render.com Deployment..."
echo ""

# render.yaml is already created, just verify it
if [ ! -f "render.yaml" ]; then
    echo "❌ render.yaml not found!"
    exit 1
fi

echo "✅ render.yaml verified"

cat << 'EOF'

🎉 RENDER.COM SETUP READY!

Next steps:
1. Push code to GitHub
   git push origin main

2. Go to https://dashboard.render.com

3. Click "New +" → "Web Service"

4. Select your GitHub repository

5. Configure:
   Name: agentic-rag-backend
   Branch: main
   Build Command: cd backend && pip install -r requirements.txt
   Start Command: cd backend && uvicorn main:app --host 0.0.0.0 --port 8000
   
   Or just select "agentic-rag" and Render will auto-detect from render.yaml

6. Click "Advanced" and add environment variables:
   - OPENAI_API_KEY: your-key
   - ANTHROPIC_API_KEY: your-key (optional)
   - LLM_PROVIDER: openai
   - ENVIRONMENT: production

7. Click "Create Web Service"

8. Wait 5-10 minutes for deployment

9. Copy the service URL

10. Create another service for frontend:
    - Same steps
    - Build: cd frontend && npm install && npm run build
    - Start: npm run preview
    - Set VITE_API_URL environment variable to your backend URL

Done! 🚀

EOF
