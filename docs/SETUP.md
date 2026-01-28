# Setup Guide

Complete setup instructions for the Receipt Tracking App.

## Prerequisites

### Required
- Docker 20.10+
- Docker Compose 2.0+
- 4GB RAM minimum
- 10GB disk space

### Optional
- Chrome or Firefox browser (for extension)
- Anthropic API key (for Claude)
- OpenAI API key (for GPT-4)
- Ollama (for local LLM)

## Installation Steps

### 1. Clone Repository

```bash
git clone <repository-url>
cd shop_track
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```bash
# Required: Actual Budget credentials (set after first run)
ACTUAL_PASSWORD=your-password
BUDGET_ID=your-budget-sync-id

# Choose LLM Provider
# Option A: Use Ollama (free, local)
LLM_PROVIDER=ollama/llama3.2
OLLAMA_BASE_URL=http://host.docker.internal:11434

# Option B: Use Claude (requires API key)
# LLM_PROVIDER=claude-3-5-sonnet
# ANTHROPIC_API_KEY=sk-ant-xxx

# Option C: Use GPT-4 (requires API key)
# LLM_PROVIDER=gpt-4
# OPENAI_API_KEY=sk-xxx
```

### 3. Start Services

```bash
docker-compose up -d
```

This will start:
- Actual Budget Server (port 5006)
- Receipt OCR Server (port 8000)
- PostgreSQL Database (port 5432)

Check status:
```bash
docker-compose ps
```

### 4. Set Up Actual Budget

1. Open http://localhost:5006 in your browser
2. Create a new budget or import existing
3. Note your budget file name
4. Set a server password
5. Add these to `.env`:
   ```bash
   ACTUAL_PASSWORD=your-password
   BUDGET_ID=your-budget-name
   ```

6. Restart OCR server:
   ```bash
   docker-compose restart receipt-ocr-server
   ```

### 5. Install Browser Extension

#### Chrome

1. Open `chrome://extensions/`
2. Enable "Developer mode" (top right)
3. Click "Load unpacked"
4. Select `actual-pwa-extension/` folder

#### Firefox

1. Open `about:debugging#/runtime/this-firefox`
2. Click "Load Temporary Add-on"
3. Select `actual-pwa-extension/manifest.json`

#### Configure Extension

1. Click extension icon
2. Set OCR Server URL: `http://localhost:8000`
3. Get account ID from Actual Budget:
   - Open Actual Budget
   - Go to Accounts
   - Click account name
   - Copy ID from URL
4. Save settings

### 6. Test Installation

```bash
# Health check
curl http://localhost:8000/health

# Test OCR extraction (requires a receipt image)
curl -X POST http://localhost:8000/api/receipts/extract \
  -F "file=@sample_receipt.jpg"
```

## Using Local LLM (Ollama)

### Install Ollama

```bash
# Linux/Mac
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# Download from https://ollama.com/download
```

### Pull Model

```bash
ollama pull llama3.2
```

### Configure

Update `.env`:
```bash
LLM_PROVIDER=ollama/llama3.2
OLLAMA_BASE_URL=http://host.docker.internal:11434
```

For Linux, you may need to use:
```bash
OLLAMA_BASE_URL=http://172.17.0.1:11434
```

Restart services:
```bash
docker-compose restart receipt-ocr-server
```

## Troubleshooting

### OCR Server Won't Start

Check logs:
```bash
docker-compose logs receipt-ocr-server
```

Common issues:
- Missing environment variables
- Port 8000 already in use
- Insufficient memory

### Extension Not Working

1. Check extension is enabled
2. Verify OCR server URL in settings
3. Check browser console for errors (F12)
4. Ensure Actual Budget is open in same browser

### Ollama Connection Failed

1. Verify Ollama is running:
   ```bash
   ollama list
   ```

2. Test from Docker container:
   ```bash
   docker exec -it shop_track-receipt-ocr-server-1 curl http://host.docker.internal:11434
   ```

3. Check firewall settings

### Poor OCR Accuracy

1. Ensure receipt image is:
   - Well-lit
   - In focus
   - High resolution (min 1000px width)
   - Not skewed

2. Try preprocessing:
   - Increase contrast
   - Convert to grayscale
   - Rotate if needed

## Next Steps

- [Configuration Reference](CONFIGURATION.md)
- [API Documentation](API.md)
- [User Guide](USER_GUIDE.md)
