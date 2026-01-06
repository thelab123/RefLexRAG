#!/bin/bash

# Quick start guide for Vercel + Railway combo
# Frontend on Vercel, Backend on Railway

echo "🚀 Preparing for Vercel + Railway Deployment..."
echo ""

# Create vercel.json for frontend
cat > frontend/vercel.json << 'EOF'
{
  "buildCommand": "npm run build",
  "outputDirectory": "dist",
  "env": {
    "VITE_API_URL": "@api_url"
  }
}
EOF

echo "✅ Created vercel.json for frontend"

cat << 'EOF'

🎉 VERCEL + RAILWAY SETUP!

This gives you:
- Frontend on Vercel (global CDN, super fast)
- Backend on Railway (24/7 running, $5/mo free credits)

STEP 1: Deploy Backend on Railway
─────────────────────────────────

1. Go to https://railway.app
2. Sign in with GitHub
3. Click "New Project"
4. Select your repository
5. Select "backend" folder
6. Add environment variables:
   - OPENAI_API_KEY: your-key
   - LLM_PROVIDER: openai
7. Deploy
8. Copy your Railway URL (e.g., https://your-project.railway.app)

STEP 2: Deploy Frontend on Vercel
──────────────────────────────────

1. Go to https://vercel.com
2. Click "Import Project"
3. Select your GitHub repository
4. Configure:
   - Framework: Other
   - Root Directory: frontend
   - Build: npm run build
   - Output: dist

5. Click "Environment Variables"
6. Add:
   - Name: VITE_API_URL
   - Value: https://your-railway-url.railway.app

7. Click "Deploy"
8. Wait for deployment
9. Your frontend is live! 🚀

Done! Your app is now globally fast! ⚡

EOF
