# n8n Workflow Popularity Dashboard Startup Script
# PowerShell version for Windows

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "n8n Workflow Popularity Dashboard" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ and try again" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if we're in the right directory
if (-not (Test-Path "main.py")) {
    Write-Host "❌ Please run this from the project directory" -ForegroundColor Red
    Write-Host "Current directory: $(Get-Location)" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Install dependencies if requirements.txt exists
if (Test-Path "requirements.txt") {
    Write-Host "📦 Installing/updating dependencies..." -ForegroundColor Yellow
    try {
        pip install -r requirements.txt
        Write-Host "✅ Dependencies installed successfully" -ForegroundColor Green
    } catch {
        Write-Host "⚠️  Warning: Failed to install some dependencies" -ForegroundColor Yellow
        Write-Host "You may need to run: pip install -r requirements.txt" -ForegroundColor Yellow
    }
    Write-Host ""
}

# Start the application
Write-Host "🚀 Starting n8n Workflow Popularity Dashboard..." -ForegroundColor Green
Write-Host ""

try {
    python start.py
} catch {
    Write-Host "❌ Failed to start the application" -ForegroundColor Red
    Write-Host "Error: $_" -ForegroundColor Red
}

Read-Host "Press Enter to exit"
