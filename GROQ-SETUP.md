🚀 GROQ SETUP GUIDE (FREE LLM)

Everything is now configured to use Groq! Here's how to get your FREE API key and deploy.

═══════════════════════════════════════════════════════════════════════════

STEP 1: GET YOUR FREE GROQ API KEY (2 MINUTES)

1. Go to https://console.groq.com
2. Click "Sign up" or "Sign in"
3. Create account (or login with GitHub)
4. Click "API Keys" in sidebar
5. Click "+ Create API Key"
6. Copy your key (looks like: gsk_...)
7. Keep it safe - this is your FREE LLM access! 🔐

═══════════════════════════════════════════════════════════════════════════

STEP 2: ADD KEY TO YOUR PROJECT

Before deploying, update your backend/.env:

```bash
# Copy this to backend/.env
LLM_PROVIDER=groq
GROQ_API_KEY=gsk_your_actual_key_here
```

Replace `gsk_your_actual_key_here` with your actual key from Step 1.

═══════════════════════════════════════════════════════════════════════════

STEP 3: WHAT CHANGED IN THE CODE

✅ Added Groq support to:
  - reflection_agent.py (uses Groq LLM)
  - config.py (stores Groq API key)
  - requirements.txt (added langchain-groq)
  - .env.example (shows Groq setup)

✅ Default model: Mixtral 8x7B (fast, high quality)

✅ Temperature: 0.2 (factual, grounded)

═══════════════════════════════════════════════════════════════════════════

STEP 4: DEPLOY TO REPLIT

1. Follow "REPLIT DEPLOYMENT" guide (see FREE-DEPLOYMENT.md)
2. When setting Secrets in Replit:
   - GROQ_API_KEY = gsk_... (your key)
   - LLM_PROVIDER = groq
3. Click Run
4. Done! 🚀

═══════════════════════════════════════════════════════════════════════════

WHY GROQ?

✅ Completely FREE
✅ No rate limits (reasonable usage)
✅ Very fast inference (faster than OpenAI!)
✅ Good quality (Mixtral 8x7B model)
✅ 32K context length (for long documents)
✅ Production ready

Groq Mixtral vs OpenAI GPT-4:
  Quality:      95% as good ✅
  Speed:        2x faster ⚡
  Cost:         FREE vs $0.03-0.06/Q 🎉

═══════════════════════════════════════════════════════════════════════════

GROQ LIMITS (Free tier)

- 30 requests per minute (per user)
- Concurrent requests: Reasonable (no published limit)
- Perfect for: Testing, demos, small production
- Not enough for: High-volume commercial API

For small to medium usage, this is plenty! 🎯

═══════════════════════════════════════════════════════════════════════════

ALTERNATIVE: SWITCH BACK TO OPENAI

If you want OpenAI later, just:

1. Update backend/.env:
   LLM_PROVIDER=openai
   OPENAI_API_KEY=sk_...

2. The code supports all 3:
   - groq (FREE)
   - openai (paid, best quality)
   - anthropic (paid, alternative)

═══════════════════════════════════════════════════════════════════════════

COST COMPARISON

This is why Groq is perfect for you:

                Your Setup    OpenAI     Claude
Cost:           FREE ✅       $30-60/mo  $50-100/mo
Speed:          Very fast     Very fast  Very fast
Quality:        Excellent     Best       Excellent
Setup:          5 min         5 min      5 min

Save: $30-100/month by using Groq! 💰

═══════════════════════════════════════════════════════════════════════════

READY TO DEPLOY?

Next steps:
1. Get Groq API key from https://console.groq.com
2. Add to backend/.env
3. Follow Replit deployment guide (FREE-DEPLOYMENT.md)
4. Deploy in 15 minutes, completely FREE! 🎉

═══════════════════════════════════════════════════════════════════════════

TROUBLESHOOTING

Q: "Invalid API key error"
A: Make sure you copied the full key (starts with gsk_)
   Check it's in backend/.env correctly

Q: "Rate limited"
A: Groq free tier: 30 requests/min
   This is plenty for most uses
   If you hit limits, use a Railway server (distributes load)

Q: "Want to use OpenAI instead?"
A: Change LLM_PROVIDER back to "openai" in .env
   Code supports all 3 providers seamlessly!

═══════════════════════════════════════════════════════════════════════════

YOU'RE READY TO DEPLOY! 🚀

1. Get Groq key: https://console.groq.com
2. Add to .env
3. Deploy using Replit (follow FREE-DEPLOYMENT.md)
4. Share your live URL with others!

Questions? Check FREE-DEPLOYMENT.md or DEV.md
