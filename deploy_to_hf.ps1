# PowerShell script to deploy backend to Hugging Face Space
# Run this script after logging in with: huggingface-cli login

Write-Host "Starting deployment to Hugging Face Space..." -ForegroundColor Green

# Define variables
$spaceRepo = "https://huggingface.co/spaces/ashar0331222/phasees_02"
$currentDir = Get-Location
$backendDir = Join-Path $currentDir "backend"
$spaceDir = Join-Path $currentDir "phasees_02"

Write-Host "Cloning Hugging Face Space repository..." -ForegroundColor Yellow
if (Test-Path $spaceDir) {
    Remove-Item -Recurse -Force $spaceDir
}
git clone $spaceRepo $spaceDir

if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to clone the repository. Please check your internet connection and permissions." -ForegroundColor Red
    exit 1
}

Write-Host "Copying backend files to Space directory..." -ForegroundColor Yellow
Set-Location $spaceDir

# Remove all files except .git directory
Get-ChildItem -Path . -Exclude ".git" | Remove-Item -Recurse -Force

# Copy backend files to space directory
Copy-Item -Path "$backendDir\*" -Destination . -Recurse

# Create README.md for the Space if it doesn't exist
$readmePath = Join-Path $spaceDir "README.md"
if (-not (Test-Path $readmePath)) {
    @"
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
"@ | Out-File -FilePath $readmePath -Encoding UTF8
}

Write-Host "Configuring git and committing changes..." -ForegroundColor Yellow
git config user.email "deployment@huggingface.example"
git config user.name "HuggingFace Deploy Bot"
git add .
$commitResult = git commit -m "Deploy FastAPI backend with CORS configuration for Vercel frontend

- Updated CORS settings to allow Vercel frontend domain
- Updated Dockerfile for Hugging Face compatibility
- Added startup script for optimized performance
- Configured for port 7860 and 0.0.0.0 binding
- Added Hugging Face specific configurations"

if ($commitResult) {
    Write-Host "Pushing changes to Hugging Face Space..." -ForegroundColor Yellow
    git push origin main

    if ($LASTEXITCODE -eq 0) {
        Write-Host "Successfully deployed to Hugging Face Space!" -ForegroundColor Green
        Write-Host "Your backend should be available shortly at: https://ashar0331222-phasees-02.hf.space" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "Note: The build process may take 2-5 minutes. Please wait for the Space to become active." -ForegroundColor Yellow
    } else {
        Write-Host "Error: Failed to push changes to the repository." -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "No changes to commit (files may already be up to date)." -ForegroundColor Yellow
}

# Return to original directory
Set-Location $currentDir
Write-Host "Deployment process completed!" -ForegroundColor Green
Write-Host "Please remember to redeploy your Vercel frontend to pick up the new API configuration."