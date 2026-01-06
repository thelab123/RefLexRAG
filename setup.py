#!/usr/bin/env python3

# Setup script for quick installation

import os
import subprocess
import sys

def run_command(cmd, cwd=None):
    """Run a shell command"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"Exception: {e}")
        return False

def setup_backend():
    """Setup backend"""
    print("Setting up backend...")
    
    if not os.path.exists("backend/.env"):
        print("Copying backend/.env.example to backend/.env")
        subprocess.run("cp backend/.env.example backend/.env", shell=True)
    
    if run_command("pip install -r requirements.txt", cwd="backend"):
        print("✓ Backend dependencies installed")
        return True
    return False

def setup_frontend():
    """Setup frontend"""
    print("Setting up frontend...")
    
    if not os.path.exists("frontend/.env"):
        print("Copying frontend/.env.example to frontend/.env")
        subprocess.run("cp frontend/.env.example frontend/.env", shell=True)
    
    if run_command("npm install", cwd="frontend"):
        print("✓ Frontend dependencies installed")
        return True
    return False

def main():
    print("=== Agentic RAG Setup ===\n")
    
    # Setup backend
    if not setup_backend():
        print("✗ Backend setup failed")
        sys.exit(1)
    
    # Setup frontend
    if not setup_frontend():
        print("✗ Frontend setup failed")
        sys.exit(1)
    
    print("\n=== Setup Complete ===")
    print("\nNext steps:")
    print("1. Edit backend/.env and add your API keys")
    print("2. Run backend: cd backend && python -m uvicorn main:app --reload")
    print("3. Run frontend: cd frontend && npm run dev")
    print("\nVisit http://localhost:5173 in your browser")

if __name__ == "__main__":
    main()
