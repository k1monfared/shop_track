# Contributing to Receipt Tracking App

Thank you for your interest in contributing! This project follows a structured development plan.

## Getting Started

1. Read the [Implementation Plan](PLAN.md)
2. Check the [Project Status](STATUS.log)
3. Review [open issues](https://github.com/yourusername/shop_track/issues)

## Development Setup

### Prerequisites

- Docker & Docker Compose
- Python 3.11+ (for local development)
- Node.js (for extension development)
- Git

### Local Development

```bash
# Clone repository
git clone <repo-url>
cd shop_track

# Set up environment
cp .env.example .env
# Edit .env with your configuration

# Option 1: Run with Docker
docker-compose up -d

# Option 2: Run locally (for development)
cd receipt-ocr-server
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn main:app --reload
```

## Project Structure

```
shop_track/
├── receipt-ocr-server/      # Backend Python service
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration
│   ├── ocr/                 # OCR extraction
│   ├── llm/                 # LLM integration
│   ├── matching/            # Fuzzy matching
│   ├── actual/              # Actual Budget API
│   ├── models/              # Data models
│   └── tests/               # Unit tests
├── actual-pwa-extension/    # Browser extension
└── docs/                    # Documentation
```

## Development Workflow

### 1. Pick a Task

Check current phase in [STATUS.log](STATUS.log) and pick a task:
- Phase 1: OCR and LLM extraction
- Phase 2: Matching engine
- Phase 3: Actual Budget integration
- Phase 4: PWA interface
- Phase 5: Production readiness

### 2. Create a Branch

```bash
git checkout -b feature/your-feature-name
```

Branch naming conventions:
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `test/` - Test additions

### 3. Make Changes

Follow these guidelines:

**Python Code**:
- Use type hints
- Follow PEP 8 style guide
- Add docstrings to functions
- Keep functions focused and small

**Testing**:
- Write tests for new features
- Ensure existing tests pass
- Aim for >80% code coverage

**Documentation**:
- Update README if needed
- Add docstrings to code
- Update API docs for new endpoints

### 4. Test Your Changes

```bash
# Run tests
cd receipt-ocr-server
pytest tests/

# Run linting
flake8 .
black .

# Test with Docker
docker-compose up --build
```

### 5. Commit Your Changes

Follow conventional commit format:

```bash
git commit -m "feat: add receipt preprocessing"
git commit -m "fix: correct date parsing in matcher"
git commit -m "docs: update API documentation"
```

Types:
- `feat` - New feature
- `fix` - Bug fix
- `docs` - Documentation
- `test` - Tests
- `refactor` - Code refactoring
- `chore` - Maintenance

### 6. Push and Create PR

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear description of changes
- Reference to related issues
- Screenshots (if UI changes)
- Test results

## Code Style

### Python

```python
# Use type hints
def extract_text(image_bytes: bytes) -> str:
    """Extract text from image bytes."""
    pass

# Use Pydantic for validation
from pydantic import BaseModel

class Receipt(BaseModel):
    merchant: str
    total: float
    date: datetime
```

### JavaScript

```javascript
// Use async/await
async function processReceipt(file) {
  const formData = new FormData();
  formData.append('file', file);

  const response = await fetch(url, {
    method: 'POST',
    body: formData
  });

  return await response.json();
}
```

## Testing Guidelines

### Unit Tests

```python
# tests/test_matcher.py
import pytest
from matching.fuzzy_matcher import ReceiptMatcher

def test_merchant_normalization():
    matcher = ReceiptMatcher()
    normalized = matcher.normalize_merchant("WAL-MART #1234")
    assert normalized == "WALMART"
```

### Integration Tests

Test end-to-end workflows:
1. Upload receipt
2. Extract data
3. Match transaction
4. Verify result

### Manual Testing

Use the test script:
```bash
./test-setup.sh
```

## Documentation

### Code Documentation

- Add docstrings to all functions
- Use clear variable names
- Comment complex logic

### User Documentation

Update if you change:
- Installation steps (README.md)
- API endpoints (docs/API.md)
- Configuration options (docs/SETUP.md)

## Issue Guidelines

### Reporting Bugs

Include:
- Environment (OS, Docker version, etc.)
- Steps to reproduce
- Expected vs actual behavior
- Logs/screenshots

### Feature Requests

Include:
- Use case description
- Proposed solution
- Alternative approaches considered
- Impact on existing features

## Questions?

- Check [Documentation](docs/)
- Review [Implementation Plan](PLAN.md)
- Open an issue for discussion

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
