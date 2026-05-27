# Development Guide for Jarvis AI Assistant

## Setup

```bash
# Clone and setup
git clone https://github.com/blackdevil245/jarvis-assistant.git
cd jarvis-assistant
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Running the Application

```bash
# Start API server
uvicorn backend.api.main:app --reload

# Or with CLI
python -m cli.main start --reload

# Run tests
pytest tests/ -v

# Code quality
black backend/ tests/
flake8 backend/
mypy backend/
```

## Project Structure

```
backend/
├── core/          # Orchestration & task management
├── models/        # ML/AI models
├── api/           # FastAPI routes
├── integrations/  # Database & APIs
├── voice/         # Voice processing
└── utils/         # Utilities
```

## Adding Features

### New API Endpoint

1. Add to `backend/api/routes.py`
2. Create test in `tests/test_api.py`
3. Document in API docs

### New Model

1. Create in `backend/models/`
2. Extend `BaseModel`
3. Add tests in `tests/`

## Code Standards

- PEP 8 style guide
- Type hints required
- Google-style docstrings
- 80%+ test coverage

## Docker Development

```bash
docker-compose up -d
```

This starts PostgreSQL, Redis, MongoDB, and Jarvis API.

## Troubleshooting

- Port in use: `lsof -i :8000` on Linux/macOS
- DB connection: Check PostgreSQL is running
- Module errors: Ensure virtual environment is activated
