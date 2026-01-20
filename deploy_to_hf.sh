#!/bin/bash
# Bash script to deploy backend to Hugging Face Space
# Run this script after logging in with: huggingface-cli login

echo -e "\033[32mStarting deployment to Hugging Face Space...\033[0m"

# Define variables
SPACE_REPO="https://huggingface.co/spaces/ashar0331222/phasees_02"
CURRENT_DIR=$(pwd)
BACKEND_DIR="$CURRENT_DIR/backend"
SPACE_DIR="$CURRENT_DIR/phasees_02"

echo -e "\033[33mCloning Hugging Face Space repository...\033[0m"
if [ -d "$SPACE_DIR" ]; then
    rm -rf "$SPACE_DIR"
fi
git clone "$SPACE_REPO" "$SPACE_DIR"

if [ $? -ne 0 ]; then
    echo -e "\033[31mError: Failed to clone the repository. Please check your internet connection and permissions.\033[0m"
    exit 1
fi

echo -e "\033[33mCopying backend files to Space directory...\033[0m"
cd "$SPACE_DIR"

# Remove all files except .git directory
rm -rf .[^.]* * 2>/dev/null || true

# Copy backend files to space directory
cp -r "$BACKEND_DIR"/* ./

# Create README.md for the Space if it doesn't exist
if [ ! -f "README.md" ]; then
cat > README.md << 'EOL'
---
title: Todo Backend API
emoji: 🚀
colorFrom: blue
colorTo: yellow
sdk: docker
app_file: main.py
---

# Todo Backend API

This is a FastAPI-based backend for the Todo application deployed on Hugging Face Spaces.

## API Endpoints
- GET / - Welcome message
- GET / - Welcome message (root)
- GET /health - Health check
- GET /api/tasks - Task management endpoints
- GET /api/dashboard - Dashboard endpoints

## Configuration
The application is configured to run on port 7860 as required by Hugging Face Spaces.
EOL
fi

echo -e "\033[33mConfiguring git and committing changes...\033[0m"
git config user.email "deployment@huggingface.example"
git config user.name "HuggingFace Deploy Bot"
git add .

COMMIT_OUTPUT=$(git commit -m "Deploy FastAPI backend with CORS configuration for Vercel frontend

- Updated CORS settings to allow Vercel frontend domain
- Updated Dockerfile for Hugging Face compatibility
- Added startup script for optimized performance
- Configured for port 7860 and 0.0.0.0 binding
- Added Hugging Face specific configurations")

if [ -n "$COMMIT_OUTPUT" ]; then
    echo -e "\033[33mPushing changes to Hugging Face Space...\033[0m"
    git push origin main

    if [ $? -eq 0 ]; then
        echo -e "\033[32mSuccessfully deployed to Hugging Face Space!\033[0m"
        echo -e "\033[36mYour backend should be available shortly at: https://ashar0331222-phasees-02.hf.space\033[0m"
        echo -e ""
        echo -e "\033[33mNote: The build process may take 2-5 minutes. Please wait for the Space to become active.\033[0m"
    else
        echo -e "\033[31mError: Failed to push changes to the repository.\033[0m"
        exit 1
    fi
else
    echo -e "\033[33mNo changes to commit (files may already be up to date).\033[0m"
fi

# Return to original directory
cd "$CURRENT_DIR"
echo -e "\033[32mDeployment process completed!\033[0m"
echo -e "Please remember to redeploy your Vercel frontend to pick up the new API configuration."