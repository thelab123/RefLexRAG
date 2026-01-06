#!/bin/bash

# Quick setup for Replit deployment
# This script prepares your project for Replit

echo "🚀 Preparing for Replit Deployment..."
echo ""

# Create .replit file
cat > .replit << 'EOF'
# Replit configuration
run = "cd backend && python -m uvicorn main:app --host 0.0.0.0 --port 8000"
language = "python3"

[nix]
channel = "stable-22_11"
packages = ["python310", "nodejs_18"]
EOF

echo "✅ Created .replit configuration"

# Create replit.nix for dependencies
cat > replit.nix << 'EOF'
{ pkgs }: {
  deps = [
    pkgs.python310
    pkgs.python310Packages.pip
    pkgs.nodejs_18
  ];
}
EOF

echo "✅ Created replit.nix"

# Instructions
cat << 'EOF'

🎉 REPLIT SETUP COMPLETE!

Next steps:
1. Push this code to GitHub
2. Go to https://replit.com and sign in with GitHub
3. Click "Create" → "Import from GitHub"
4. Paste your repo URL
5. Click "Import"
6. Go to Tools (wrench icon) → Secrets
7. Add these secrets:
   - OPENAI_API_KEY: your-key
   - ANTHROPIC_API_KEY: your-key (optional)
   - LLM_PROVIDER: openai
8. Click "Run"
9. Wait 2-3 minutes...
10. Your app is live! 🚀

EOF
