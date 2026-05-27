# Jarvis AI Assistant Documentation

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Installation Guide](#installation-guide)
3. [API Documentation](#api-documentation)
4. [Development Guide](#development-guide)
5. [Deployment Guide](#deployment-guide)
6. [Contributing Guidelines](#contributing-guidelines)

## Architecture Overview

### System Components

Jarvis follows a modular microservices-inspired architecture with clear separation of concerns:

- **Core Engine**: AI decision making and orchestration
- **API Layer**: FastAPI REST endpoints
- **Models**: ML/AI components (NLP, Intent Classification)
- **Voice Processing**: Speech-to-text and text-to-speech
- **Integrations**: Database, cache, and external APIs
- **Utilities**: Validation, logging, i18n

## Installation Guide

### Prerequisites
- Python 3.10+
- pip or Poetry
- PostgreSQL 13+
- Redis 6+

### Quick Start

```bash
git clone https://github.com/blackdevil245/jarvis-assistant.git
cd jarvis-assistant
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m backend.api.main
```

## API Documentation

### Base URL
```
http://localhost:8000/api
```

### Endpoints

- `GET /health` - Health check
- `POST /tasks` - Create task
- `GET /tasks/{id}` - Get task
- `POST /voice/transcribe` - Speech-to-text
- `POST /voice/synthesize` - Text-to-speech

## Development Guide

See DEVELOPMENT.md for detailed development instructions.

## Deployment

Docker deployment:
```bash
docker build -t jarvis .
docker run -p 8000:8000 jarvis
```

## Contributing

See CONTRIBUTING.md for guidelines.
