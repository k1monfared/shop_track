# Quick Start Guide

Get the Receipt Tracking App running in under 10 minutes.

## Prerequisites Check

```bash
docker --version       # Should be 20.10+
docker-compose --version  # Should be 2.0+
```

## Installation (5 minutes)

### 1. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# For testing with local LLM (free, no API keys needed):
# Edit .env and set:
#   LLM_PROVIDER=ollama/llama3.2
#   OLLAMA_BASE_URL=http://host.docker.internal:11434
```

### 2. Install Ollama (if using local LLM)

**Mac/Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2
```

**Windows:**
- Download from https://ollama.com/download
- Run installer
- Open terminal: `ollama pull llama3.2`

### 3. Start Services

```bash
# Run the setup test script
./test-setup.sh

# Or manually:
docker-compose up -d
```

Wait 30 seconds for services to initialize.

### 4. Set Up Actual Budget (First Time Only)

1. Open http://localhost:5006
2. Click "Create new budget" or "Import budget"
3. Set a password (remember this!)
4. Create or import your budget
5. Note the budget name from the URL

### 5. Update Configuration

```bash
# Edit .env with your values:
ACTUAL_PASSWORD=your-password-from-step-4
BUDGET_ID=your-budget-name-from-step-4

# Restart OCR server to pick up changes:
docker-compose restart receipt-ocr-server
```

### 6. Install Browser Extension

**Chrome:**
1. Open `chrome://extensions/`
2. Enable "Developer mode" (toggle in top-right)
3. Click "Load unpacked"
4. Select the `actual-pwa-extension/` folder
5. Pin the extension (click puzzle icon, then pin)

**Firefox:**
1. Open `about:debugging#/runtime/this-firefox`
2. Click "Load Temporary Add-on"
3. Navigate to `actual-pwa-extension/manifest.json`
4. Click "Open"

### 7. Configure Extension

1. Click the extension icon
2. Set OCR Server: `http://localhost:8000`
3. Get your Account ID:
   - Open Actual Budget
   - Go to "Accounts" in sidebar
   - Click on an account
   - Copy the ID from the URL (e.g., `account_abc123`)
4. Enter Account ID in extension
5. Click "Save Settings"

## Testing (2 minutes)

### Test 1: Health Check

```bash
curl http://localhost:8000/health
```

Expected output:
```json
{
  "status": "healthy",
  "timestamp": "2026-01-27T...",
  "services": {
    "ocr": "ready",
    "llm": "ready",
    "storage": "ready"
  }
}
```

### Test 2: Receipt Extraction (Optional)

If you have a receipt image:

```bash
curl -X POST http://localhost:8000/api/receipts/extract \
  -F "file=@/path/to/receipt.jpg"
```

### Test 3: Process Receipt via Extension

1. Open Actual Budget in browser
2. Click the "📷 Scan Receipt" button (floating bottom-right)
3. Upload a receipt image
4. Wait for processing (~5-10 seconds)
5. Check for success notification
6. Refresh page to see new/updated transaction

## Troubleshooting

### OCR Server Won't Start

```bash
# Check logs
docker-compose logs receipt-ocr-server

# Common fixes:
# 1. Port 8000 in use - change in docker-compose.yml
# 2. Missing .env file - copy from .env.example
# 3. Not enough memory - ensure 4GB+ available
```

### Extension Not Working

1. Check extension is enabled in browser
2. Verify OCR Server URL: http://localhost:8000
3. Check browser console (F12) for errors
4. Ensure Actual Budget is open in same browser

### Ollama Connection Failed

```bash
# Check Ollama is running
ollama list

# Test from Docker container
docker exec -it shop_track-receipt-ocr-server-1 \
  curl http://host.docker.internal:11434

# Linux users may need to use:
# OLLAMA_BASE_URL=http://172.17.0.1:11434
```

### Poor OCR Results

Receipt image quality checklist:
- ✓ Well-lit (no shadows)
- ✓ In focus (text readable)
- ✓ High resolution (min 1000px width)
- ✓ Not skewed or rotated
- ✓ Full receipt visible (no cropping)

## Next Steps

- Add more transactions to Actual Budget
- Import CSV from your bank
- Test receipt matching with various merchants
- Review [Full Documentation](docs/SETUP.md)
- Check [API Documentation](docs/API.md)

## Getting Help

- Documentation: [docs/](docs/)
- Issues: GitHub Issues
- Implementation Plan: [PLAN.md](PLAN.md)

## Stopping Services

```bash
# Stop all services
docker-compose down

# Stop and remove data (complete reset)
docker-compose down -v
```

## Quick Reference

| Service | URL | Purpose |
|---------|-----|---------|
| Actual Budget | http://localhost:5006 | Budget management |
| OCR Server | http://localhost:8000 | Receipt processing |
| API Docs | http://localhost:8000/docs | Interactive API docs |
| Health Check | http://localhost:8000/health | Service status |

Enjoy tracking your receipts!
