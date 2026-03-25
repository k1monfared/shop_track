# Receipt Tracking App

**Status**: 🔴 POC | **Mode**: 🤖 Claude Code | **Updated**: 2026-01-27

A privacy-first receipt tracking system that extends [Actual Budget](https://actualbudget.com) with OCR and intelligent transaction matching capabilities.

## Features

- **100% Open Source** - No proprietary dependencies
- **OCR Receipt Processing** - Extract merchant, date, total, and line items
- **Switchable LLM Providers** - Use Claude, GPT-4, or local Llama models
- **Smart Transaction Matching** - Fuzzy matching handles 1-2 day bank delays
- **PWA Support** - Camera access via browser extension
- **Privacy-First** - Local data storage, optional OCR server

## Architecture

This system consists of three tiers:

1. **Actual Budget** (official release, no modifications)
   - Local-first SQLite database
   - Transaction management
   - CSV import support

2. **Receipt OCR Server** (this repository)
   - FastAPI backend with PaddleOCR + LiteLLM
   - Smart fuzzy matching engine
   - Interfaces with Actual Budget API

3. **PWA Extension** (browser extension)
   - Camera interface for receipt capture
   - Uploads to OCR server
   - Displays match results

## Quick Start

### Prerequisites

- Docker & Docker Compose
- Chrome/Firefox browser (for extension)
- (Optional) API keys for Claude or GPT-4

### Installation

1. Clone the repository:
```bash
git clone https://github.com/k1monfared/shop_track.git
cd shop_track
```

2. Configure environment:
```bash
cp .env.example .env
# Edit .env with your settings
```

3. Start services:
```bash
docker-compose up -d
```

4. Access services:
   - Actual Budget: http://localhost:5006
   - OCR Server: http://localhost:8000

5. Install browser extension:
   - Open Chrome/Firefox extensions page
   - Enable Developer Mode
   - Load unpacked extension from `actual-pwa-extension/`

### Configuration

See `.env.example` for all configuration options:

- **LLM Provider**: Choose between commercial (Claude, GPT-4) or local (Ollama)
- **OCR Engine**: PaddleOCR (default) or Google Vision
- **Storage**: Local filesystem or S3
- **Matching Settings**: Date window and confidence threshold

## Usage

### Processing a Receipt

1. Open Actual Budget in your browser
2. Click the "📷 Scan Receipt" button (added by extension)
3. Take a photo or upload an image
4. Review the extracted data and matches
5. Confirm or edit as needed

### Manual Processing (API)

```bash
curl -X POST http://localhost:8000/api/receipts/process \
  -F "file=@receipt.jpg" \
  -F "account_id=your_account_id"
```

## Development

### Project Structure

```
shop_track/
├── receipt-ocr-server/      # Python FastAPI server
│   ├── main.py              # Application entry point
│   ├── config.py            # Configuration management
│   ├── ocr/                 # OCR extraction
│   ├── llm/                 # LLM integration
│   ├── matching/            # Fuzzy matching
│   ├── actual/              # Actual Budget API client
│   └── models/              # Data models
├── actual-pwa-extension/    # Browser extension
│   ├── manifest.json
│   ├── content.js
│   └── popup.html
└── docker-compose.yml       # Service orchestration
```

### Running Tests

```bash
cd receipt-ocr-server
pip install -r requirements.txt
pytest tests/
```

### Using Local LLM (Ollama)

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull Llama model
ollama pull llama3.2

# Update .env
LLM_PROVIDER=ollama/llama3.2
OLLAMA_BASE_URL=http://localhost:11434
```

## Documentation

- [Setup Guide](docs/SETUP.md)
- [Configuration Reference](docs/CONFIGURATION.md)
- [API Documentation](docs/API.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Implementation Plan](PLAN.md)

## Roadmap

### Phase 1: POC (Current)
- [x] Project structure
- [x] OCR service with PaddleOCR
- [x] LLM extraction with LiteLLM
- [ ] Test with 50+ sample receipts
- [ ] Validate accuracy metrics

### Phase 2: Matching Engine
- [ ] Fuzzy matching implementation
- [ ] ML-based matching with Dedupe.io
- [ ] Confidence scoring
- [ ] Handle edge cases

### Phase 3: Actual Budget Integration
- [ ] API client implementation
- [ ] Transaction creation/update
- [ ] End-to-end workflow

### Phase 4: PWA Interface
- [ ] Browser extension polish
- [ ] Mobile camera optimization
- [ ] User feedback UI

### Phase 5: Production
- [ ] Comprehensive testing
- [ ] Security audit
- [ ] Performance optimization
- [ ] Documentation completion

## Contributing

This project follows a structured development plan. See [PLAN.md](PLAN.md) for implementation details.

### Development Workflow

1. Follow the phased implementation plan
2. Write tests for new features
3. Update documentation
4. Submit PR with clear description

## License

MIT License - See [LICENSE](LICENSE) file

## Support

- Issues: https://github.com/k1monfared/shop_track/issues
- Documentation: [docs/](docs/)

## Acknowledgments

- [Actual Budget](https://actualbudget.com) - Core budgeting platform
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) - OCR engine
- [LiteLLM](https://docs.litellm.ai/) - LLM abstraction layer
- [Dedupe.io](https://dedupe.io/) - Record linkage library
