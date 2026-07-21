# 🌿 LeafLedger

A production-ready REST API for plant nursery management, built with FastAPI and PostgreSQL. LeafLedger handles plant and category inventory with JWT authentication, and includes an AI-powered RAG chatbot that lets users query their plant catalog using natural language.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| ORM | SQLModel |
| Database | PostgreSQL |
| Vector Store | pgvector |
| Auth | JWT (access + refresh tokens) |
| Embeddings | Google AI Studio (gemini-embedding-004) |
| LLM | Groq (llama-3.3-70b-versatile) |
| Agent Framework | LangGraph (ReAct agent) |
| Orchestration | LangChain |
| Package Manager | uv |
| Runtime | Python 3.12 |

---

## Features

- **Plant Management** — Full CRUD for plant records with fields for name, species, description, price, stock quantity, difficulty level, sunlight requirements, and watering frequency
- **Category Management** — Organize plants into categories with full CRUD support
- **JWT Authentication** — Secure login with short-lived access tokens and long-lived refresh tokens using OAuth2 password flow
- **Protected Routes** — All plant and category mutation endpoints require a valid JWT
- **RAG Chatbot** — `POST /chat` endpoint powered by a LangGraph ReAct agent; embeds plant records into pgvector and answers natural language queries grounded in actual inventory data
- **Global Exception Handling** — Consistent error response format across all endpoints
- **Pagination** — All list endpoints support `skip` and `limit` query parameters
- **Environment-based Config** — Settings managed via `pydantic-settings` and `.env`

---

## Project Structure

```
leafledger/
├── main.py                  # FastAPI app, router registration, lifespan
├── database.py              # SQLModel engine, session dependency
├── config.py                # Settings via pydantic-settings
├── models/
│   ├── plant.py             # Plant SQLModel table model
│   ├── category.py          # Category SQLModel table model
│   └── user.py              # User SQLModel table model
├── schemas/
│   ├── plant.py             # PlantCreate, PlantRead, PlantUpdate
│   ├── category.py          # CategoryCreate, CategoryRead, CategoryUpdate
│   ├── auth.py              # TokenResponse, RefreshRequest
│   └── chat.py              # ChatRequest, ChatResponse
├── routers/
│   ├── plants.py            # /plants CRUD routes
│   ├── categories.py        # /categories CRUD routes
│   ├── auth.py              # /auth/login, /auth/refresh
│   └── chat.py              # /chat RAG endpoint
├── services/
│   ├── auth_service.py      # Token creation, verification, password hashing
│   └── rag_service.py       # Embedding, pgvector retrieval, LangGraph agent
├── dependencies/
│   └── auth.py              # get_current_user JWT dependency
├── scripts/
│   └── embed_plants.py      # One-time script to embed all plant records into pgvector
├── .env.example
└── pyproject.toml
```

---

## Setup

### 1. Clone and install dependencies

```bash
git clone https://github.com/yourusername/leafledger.git
cd leafledger
uv sync
```

### 2. Configure environment variables

```bash
cp .env.example .env
# Edit .env with your values
```

### 3. Set up PostgreSQL

Create the database and enable the pgvector extension:

```sql
CREATE DATABASE leafledger;
\c leafledger
CREATE EXTENSION IF NOT EXISTS vector;
```

### 4. Run the application

```bash
uv run uvicorn main:app --reload
```

### 5. Embed plant records (run once after seeding data)

```bash
uv run python scripts/embed_plants.py
```

---

## Environment Variables

| Variable | Description | Example |
|---|---|---|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:pass@localhost:5432/leafledger` |
| `SECRET_KEY` | JWT signing secret | `your-secret-key-here` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token TTL | `30` |
| `REFRESH_TOKEN_EXPIRE_DAYS` | Refresh token TTL | `7` |
| `GOOGLE_API_KEY` | Google AI Studio API key for embeddings | `AIza...` |
| `GROQ_API_KEY` | Groq API key for LLM inference | `gsk_...` |

---

## API Endpoints

### Auth

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | `/auth/login` | No | Login with username and password, returns access + refresh tokens |
| POST | `/auth/refresh` | No | Exchange refresh token for a new access token |

### Plants

| Method | Path | Auth | Description |
|---|---|---|---|
| GET | `/plants` | Yes | List all plants with pagination (`skip`, `limit`) |
| POST | `/plants` | Yes | Create a new plant |
| GET | `/plants/{plant_id}` | Yes | Get a single plant by ID |
| PATCH | `/plants/{plant_id}` | Yes | Partially update a plant |
| DELETE | `/plants/{plant_id}` | Yes | Delete a plant |

### Categories

| Method | Path | Auth | Description |
|---|---|---|---|
| GET | `/categories` | Yes | List all categories with pagination |
| POST | `/categories` | Yes | Create a new category |
| GET | `/categories/{category_id}` | Yes | Get a single category by ID |
| PATCH | `/categories/{category_id}` | Yes | Partially update a category |
| DELETE | `/categories/{category_id}` | Yes | Delete a category |

### Chat (RAG)

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | `/chat` | Yes | Ask a natural language question about plants in the inventory |

---

## RAG Chatbot

The `/chat` endpoint uses a LangGraph ReAct agent to answer questions grounded in your actual plant inventory.

**How it works:**

1. User sends a natural language question (e.g. *"Which plants are suitable for beginners and need low sunlight?"*)
2. The question is embedded using Google AI Studio (`gemini-embedding-004`)
3. pgvector performs a cosine similarity search against embedded plant records
4. The top matching plants are passed as context to Groq (`llama-3.3-70b-versatile`)
5. The LLM generates a grounded answer referencing only retrieved plants
6. Response includes the answer and the list of plant names used as sources

**Request:**

```bash
curl -X POST http://localhost:8000/chat \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"question": "Which plants need low sunlight and are easy to care for?"}'
```

**Response:**

```json
{
  "answer": "Based on your inventory, Snake Plant and Pothos are both excellent choices for low sunlight conditions and are rated as easy difficulty. Both require infrequent watering and thrive in indirect light.",
  "sources": ["Snake Plant", "Pothos"]
}
```

---

## Data Models

### Plant

| Field | Type | Description |
|---|---|---|
| `id` | int | Primary key |
| `name` | str | Common plant name |
| `species` | str | Scientific species name |
| `description` | str | Plant description |
| `price` | float | Price per unit |
| `stock_quantity` | int | Units in stock |
| `difficulty_level` | enum | `easy`, `medium`, `hard` |
| `sunlight_requirement` | enum | `low`, `medium`, `high` |
| `watering_frequency` | enum | `daily`, `weekly`, `biweekly`, `monthly` |
| `category_id` | int | Foreign key to Category |

### Category

| Field | Type | Description |
|---|---|---|
| `id` | int | Primary key |
| `name` | str | Category name (unique) |
| `description` | str | Category description |

---

## Dependencies

Key packages in `pyproject.toml`:

```toml
[project]
dependencies = [
    "fastapi",
    "sqlmodel",
    "psycopg2-binary",
    "pgvector",
    "python-jose[cryptography]",
    "passlib[bcrypt]",
    "python-multipart",
    "pydantic-settings",
    "langchain",
    "langchain-google-genai",
    "langchain-groq",
    "langgraph",
    "uvicorn",
]
```

---

## Interactive Docs

Once running, visit:

- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## License

MIT