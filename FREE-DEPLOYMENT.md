# 🆓 FREE DEPLOYMENT GUIDE - Agentic RAG

Complete guide to deploy your RAG system for FREE without credit card.

## 🏆 Best Free Options Ranked

| Platform | Backend | Frontend | Free Tier | Best For |
|----------|---------|----------|-----------|----------|
| **Replit** | ✅ | ✅ | Yes (1 project) | Absolute easiest |
| **Render.com** | ✅ | ✅ | Yes (limited) | Professional feel |
| **Railway.app** | ✅ | ✅ | $5/mo free | Good middle ground |
| **Hugging Face** | ✅ | ✅ | Yes | ML-focused projects |
| **Vercel + Railway** | ✅* | ✅ | Yes | Best separation |

---

## 🥇 OPTION 1: REPLIT (EASIEST - RECOMMENDED FOR BEGINNERS)

**What you get for free:**
- Unlimited projects
- Built-in IDE
- Auto-hosting
- Custom domain
- No credit card needed

### Step-by-Step Setup

1. **Create GitHub Account** (if you don't have one)
   - Go to https://github.com
   - Sign up (FREE)

2. **Create Replit Account**
   - Go to https://replit.com
   - Click "Sign up"
   - Sign in with GitHub

3. **Import Project**
   - Click "+ Create" button
   - Choose "Import from GitHub"
   - Paste: `https://github.com/YOUR-USERNAME/agentic-rag`
   - Click "Import"

4. **Set Secrets**
   ```
   Tools → Secrets (lock icon)
   
   Add:
   OPENAI_API_KEY = sk-...
   ANTHROPIC_API_KEY = sk-ant-...
   LLM_PROVIDER = openai
   ```

5. **Configure .replit**
   - Create file: `.replit`
   - Paste:
   ```bash
   run = "cd backend && python -m uvicorn main:app --host 0.0.0.0 --port 8000"
   ```

6. **Run**
   - Click "Run" button
   - Wait 2-3 minutes for startup
   - Your app is live!

7. **Frontend Update**
   - Edit `frontend/.env`:
   ```bash
   VITE_API_URL=https://YOUR-REPLIT-URL.replit.dev
   ```

**Limitations:**
- Projects go to sleep if unused
- Limited CPU/RAM (but sufficient for demo)
- Slower than paid tiers

**Cost**: FREE ✅

---

## 🥈 OPTION 2: RENDER.COM (BEST BALANCE)

**What you get for free:**
- 1 free web service
- 0.5 GB RAM
- Shared CPU
- Custom domain
- No credit card needed (but slower than paid)

### Step-by-Step Setup

1. **Push to GitHub**
   ```bash
   cd /tmp/agentic-rag
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR-USERNAME/agentic-rag.git
   git branch -M main
   git push -u origin main
   ```

2. **Create Render Account**
   - Go to https://render.com
   - Click "Get Started"
   - Sign up with GitHub

3. **Create New Web Service**
   - Dashboard → "New +" → "Web Service"
   - Connect GitHub repository
   - Select `agentic-rag` repo

4. **Configure Backend Service**
   ```
   Name: agentic-rag-backend
   Runtime: Python 3
   Build Command: cd backend && pip install -r requirements.txt
   Start Command: cd backend && uvicorn main:app --host 0.0.0.0 --port 8000
   ```

5. **Add Environment Variables**
   ```
   OPENAI_API_KEY = sk-...
   ANTHROPIC_API_KEY = sk-ant-...
   LLM_PROVIDER = openai
   ENVIRONMENT = production
   ```

6. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment (5-10 min)
   - Copy your service URL

7. **Deploy Frontend**
   - Create another web service for frontend
   - Build Command: `cd frontend && npm install && npm run build`
   - Start Command: `npm run preview` or use Static Site
   - Set `VITE_API_URL` env var to your backend URL

**Limitations:**
- Free tier suspends after 15 min inactivity
- 0.5 GB RAM (tight for large files)
- Slower performance

**Cost**: FREE ✅

---

## 🥉 OPTION 3: RAILWAY.APP (GOOD FREE CREDITS)

**What you get:**
- $5/month free credits
- Runs 24/7
- MySQL/Postgres included
- Generous for testing

### Quick Setup

1. **Create Railway Account**
   - Go to https://railway.app
   - Sign in with GitHub

2. **Create Project**
   - Click "New Project"
   - Select "Deploy from GitHub"
   - Choose your repo

3. **Add Environment**
   - Select `backend` folder
   - Add environment variables
   - Deploy

4. **Deploy Frontend**
   - Add another service for frontend
   - Or use Vercel (see below)

**Cost**: FREE (with $5 monthly credits) ✅

---

## 🎨 OPTION 4: VERCEL + RAILWAY (BEST SEPARATION)

Use Vercel for frontend (static/fast) and Railway for backend.

### Vercel Frontend Setup

1. **Connect GitHub to Vercel**
   - Go to https://vercel.com
   - Click "Import Project"
   - Select your repo

2. **Configure**
   ```
   Framework: Other
   Root Directory: frontend
   Build: npm run build
   Output: dist
   ```

3. **Environment Variables**
   ```
   VITE_API_URL = https://your-railway-url.railway.app
   ```

4. **Deploy**
   - Click deploy
   - Get your Vercel URL

### Railway Backend Setup (same as Option 3)

---

## 🤗 OPTION 5: HUGGING FACE SPACES (ML-FOCUSED)

Best if you're familiar with Hugging Face.

1. **Create Hugging Face Account**
   - https://huggingface.co
   - Sign up (FREE)

2. **Create New Space**
   - Click "Create Space"
   - Choose "Docker"
   - Connect GitHub

3. **Add Dockerfile**
   - Create `Dockerfile` in root
   - Reference: backend/Dockerfile

4. **Deploy**
   - Auto-deploys on push

**Limitations:**
- Designed for ML, not traditional apps
- Cold start times
- Limited resources

**Cost**: FREE ✅

---

## 📋 COMPARISON TABLE

| Feature | Replit | Render | Railway | Vercel+Railway | HF Spaces |
|---------|--------|--------|---------|----------------|-----------|
| Setup Time | 5 min | 15 min | 15 min | 20 min | 20 min |
| Auto-deploy | ✅ | ✅ | ✅ | ✅ | ✅ |
| Always Running | ❌ | ❌ | ✅ | ✅ | ❌ |
| Custom Domain | ✅ | ✅ | ✅ | ✅ | ✅ |
| Ease of Use | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| Performance | Fair | Good | Excellent | Excellent | Fair |
| Perfect For | Demos/Learning | Hobby projects | Small apps | Production lite | ML projects |

---

## ⚡ QUICK COMPARISON: Which Should You Choose?

### "I want the easiest setup" → **REPLIT**
- No GitHub needed initially
- Everything in one place
- Click "Run" button
- Perfect for learning

### "I want it always running" → **RAILWAY.APP**
- Best free credits ($5/mo)
- Actually runs 24/7
- Good performance
- Simple setup

### "I want it to feel professional" → **RENDER.COM**
- Clean dashboard
- Good documentation
- Auto-deploys from GitHub
- Looks professional

### "I want maximum speed" → **VERCEL + RAILWAY**
- Vercel handles frontend (globally fast)
- Railway handles backend
- Best performance
- Requires GitHub

### "I'm already on Hugging Face" → **HF SPACES**
- Native integration
- ML-community friendly
- Easy collaboration

---

## 🔐 SECURING YOUR API KEYS

**NEVER commit API keys to GitHub!**

### For All Platforms:

1. **Create `.env` locally** (gitignored)
   ```bash
   OPENAI_API_KEY=sk-...
   ANTHROPIC_API_KEY=sk-ant-...
   ```

2. **Add to `.gitignore`**
   ```
   .env
   .env.local
   .env.*.local
   ```

3. **Set via Platform UI**
   - Replit: Tools → Secrets
   - Render: Environment
   - Railway: Variables
   - Vercel: Settings → Environment Variables

4. **Verify in `config.py`**
   ```python
   from pydantic_settings import BaseSettings
   
   class Settings(BaseSettings):
       openai_api_key: Optional[str] = None
       # ... loads from environment
   ```

---

## 📚 FREE API KEYS FOR TESTING

### OpenAI (Limited Free Tier)
- Sign up: https://platform.openai.com
- Get $5 free credits (expires after 3 months)
- Perfect for testing

### Anthropic (Claude - Limited)
- Sign up: https://console.anthropic.com
- Limited free tier available
- Good for comparison

### Alternative: Open-Source Models
Use Ollama or Hugging Face Inference API (free tier)

```python
# Use Ollama locally (free)
from langchain.llms import Ollama
llm = Ollama(model="mistral")

# Or Hugging Face (free tier)
from langchain.llms import HuggingFaceHub
llm = HuggingFaceHub(repo_id="mistralai/Mistral-7B-v0.1")
```

---

## 🚀 STEP-BY-STEP: DEPLOY ON REPLIT (EASIEST)

### Complete Walkthrough

1. **Create Free GitHub Account** (2 min)
   - https://github.com/signup
   - Verify email

2. **Create Free Replit Account** (2 min)
   - https://replit.com
   - Sign in with GitHub

3. **Push Code to GitHub** (5 min)
   ```bash
   cd /tmp/agentic-rag
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR-USERNAME/agentic-rag.git
   git branch -M main
   git push -u origin main
   ```

4. **Import to Replit** (3 min)
   - Click "Create" on Replit
   - "Import from GitHub"
   - Paste repo URL
   - Click "Import"

5. **Set Secrets** (2 min)
   - Click Tools (wrench icon)
   - Secrets
   - Add `OPENAI_API_KEY=sk-...`
   - Add `LLM_PROVIDER=openai`

6. **Create `.replit` file** (2 min)
   ```bash
   # In Replit editor, create new file: .replit
   
   run = "cd backend && python -m uvicorn main:app --host 0.0.0.0 --port 8000"
   language = "python3"
   ```

7. **Click Run** (wait 2-3 min)
   - See "Running on ..."
   - Your backend is live!

8. **Get Backend URL**
   - Copy the URL shown (e.g., `https://agentic-rag.replit.dev`)

9. **Update Frontend** (2 min)
   - Edit `frontend/.env`:
   ```bash
   VITE_API_URL=https://YOUR-REPLIT-URL.replit.dev
   ```

10. **Deploy Frontend**
    - Add another Replit
    - Same process
    - Run: `cd frontend && npm run dev`

**Total time: 20-30 minutes, completely FREE!**

---

## 🛠️ TROUBLESHOOTING FREE DEPLOYMENTS

### "Backend is timing out"
- Replit/Render free tiers are slow
- Increase timeout in frontend
- Consider Railway for 24/7 running

### "Out of memory"
- Free tiers have 0.5 GB RAM
- Clear old PDFs
- Reduce chunk size
- Consider upgrading

### "API key error"
- Verify key in platform secrets
- Check config.py loads from env
- Restart service

### "CORS errors"
- Make sure frontend VITE_API_URL is correct
- Backend already has CORS enabled
- Check for typos in URL

### "Port conflicts"
- Platform assigns port automatically
- Don't hardcode port 8000
- Use environment variable

---

## 💡 OPTIMIZATIONS FOR FREE TIER

### 1. Reduce Memory Usage
```python
# In config.py
CHUNK_SIZE = 500  # Smaller chunks
MAX_PDFS = 2      # Fewer documents
```

### 2. Optimize Embeddings
```python
# Use smaller model
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"  # Cheaper/smaller
)
```

### 3. Disable Reflection if Needed
```python
# In config.py
REFLECTION_ENABLED = False  # Save tokens
MAX_REFLECTION_ITERATIONS = 1
```

### 4. Clear Old Data
```bash
# Periodically clear chroma database
rm -rf backend/chroma_db
```

---

## 📞 GETTING CUSTOM DOMAIN FOR FREE

### Free Domain Options
1. **Freenom** - https://www.freenom.com (truly free)
2. **tk domain** - Often free through registrars
3. **Platform default** - Use Replit/Render URL

### Using Free Domain with Replit
```
Settings → Domains
Add your free domain
```

---

## 🎓 LEARNING PATH

1. **Start on Replit** - Easiest, all-in-one
2. **Learn GitHub** - Push/pull code
3. **Move to Railway** - Better for production
4. **Scale on Render/Vercel** - Professional deployments

---

## ✅ FREE DEPLOYMENT CHECKLIST

- [ ] Create GitHub account (FREE)
- [ ] Create Replit/Render account (FREE)
- [ ] Get API key (free tier)
- [ ] Push code to GitHub
- [ ] Import to platform
- [ ] Set environment variables
- [ ] Deploy
- [ ] Test endpoints
- [ ] Share URL with others

---

## 🎉 YOU'RE READY!

Choose your platform above and deploy in 20-30 minutes for completely FREE.

**Recommended for fastest start:** Replit (Step-by-step guide above)

Questions? Check the detailed setup guides in SETUP.md or COMMANDS.md!
