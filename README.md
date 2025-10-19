# Pricing Analysis API

This project implements a FastAPI-based pricing analysis system that combines database pricing data with LLM-powered insights.

## Features

- Material cost analysis and pricing calculations
- Competitor price comparison
- AI-powered insights and explanations
- Caching for improved performance
- Extensible architecture with factory patterns

## Project Structure

```
├── app/                     # FastAPI app (entrypoint)
│   ├── main.py              # FastAPI initialization
│   ├── routes/              # All endpoints
│   └── dependencies.py      # Dependency injection

├── core/                    # Business logic
│   ├── agent/               # AI agents
│   ├── pricing/             # Pricing logic
│   └── services/            # High-level orchestration

├── db/                      # Data access layer
│   ├── postgres.py          # PostgreSQL connection
│   ├── redis_cache.py       # Redis caching
│   └── repositories/        # Query logic

├── factories/               # Abstract factories
├── schemas/                 # Pydantic models
├── config/                  # Configuration
├── tests/                   # Unit tests
└── scripts/                 # Utility scripts
```

## Setup

1. Create a `.env` file with required variables:
   ```
   DATABASE_URL=postgresql://user:pass@localhost:5432/pricing_db
   OPENAI_API_KEY=your_key_here
   REDIS_HOST=localhost
   REDIS_PORT=6379
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Initialize the database:
   ```bash
   python scripts/init_db.py
   ```

4. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

## Docker Setup

Run with Docker Compose:
```bash
docker-compose up --build
```

## Testing

Run tests with:
```bash
pytest
```

## API Documentation

Once running, view the API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## License

MIT