#!/bin/bash
# Test setup script for receipt OCR server

set -e

echo "========================================="
echo "Receipt Tracking App - Setup Test"
echo "========================================="
echo ""

# Check prerequisites
echo "Checking prerequisites..."

if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker first."
    exit 1
fi
echo "✓ Docker found"

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose not found. Please install Docker Compose first."
    exit 1
fi
echo "✓ Docker Compose found"

# Check if .env exists
if [ ! -f .env ]; then
    echo ""
    echo "⚠️  .env file not found. Creating from .env.example..."
    cp .env.example .env
    echo "✓ .env created. Please edit with your configuration."
    echo ""
    echo "Minimal required configuration:"
    echo "  - ACTUAL_PASSWORD (set after first Actual Budget run)"
    echo "  - BUDGET_ID (set after creating budget)"
    echo "  - LLM_PROVIDER (default: ollama/llama3.2)"
    echo ""
fi

echo ""
echo "========================================="
echo "Starting services..."
echo "========================================="

# Start services
docker-compose up -d

echo ""
echo "Waiting for services to start..."
sleep 5

# Check service health
echo ""
echo "Checking service health..."

if curl -s http://localhost:5006 > /dev/null 2>&1; then
    echo "✓ Actual Budget server running (http://localhost:5006)"
else
    echo "⚠️  Actual Budget server not responding"
fi

if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo "✓ OCR server running (http://localhost:8000)"
    curl -s http://localhost:8000/health | python3 -m json.tool
else
    echo "⚠️  OCR server not responding"
    echo "   Check logs with: docker-compose logs receipt-ocr-server"
fi

echo ""
echo "========================================="
echo "Setup complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Open Actual Budget: http://localhost:5006"
echo "2. Create/import a budget and set password"
echo "3. Update .env with ACTUAL_PASSWORD and BUDGET_ID"
echo "4. Restart OCR server: docker-compose restart receipt-ocr-server"
echo "5. Install browser extension from actual-pwa-extension/"
echo ""
echo "To view logs:"
echo "  docker-compose logs -f"
echo ""
echo "To stop services:"
echo "  docker-compose down"
echo ""
