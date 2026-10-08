# AI Sales Assistant

A small AI-powered sales assistant for processing customer inquiries.

The application receives a customer message, uses a local knowledge base, and generates:

* a customer-facing response;
* a separate suggestion for the manager.

## Project structure


```
├── backend
│   ├── alembic
│   │   ├── versions
│   │   │   ├── 807201563aa6_add_knowledge_embeddings.py
│   │   │   ├── 89edb7487f9b_create_knowledge_documents.py
│   │   │   └── f4c6c7cb46e9_change_embedding_dimension.py
│   │   ├── env.py
│   │   ├── README
│   │   └── script.py.mako
│   ├── app
│   │   ├── core
│   │   │   ├── db
│   │   │   │   ├── base.py
│   │   │   │   ├── __init__.py
│   │   │   │   └── session.py
│   │   │   ├── config.py
│   │   │   ├── embedding.py
│   │   │   ├── __init__.py
│   │   │   └── llm.py
│   │   ├── modules
│   │   │   ├── assistant
│   │   │   │   ├── models
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   └── knowledge.py
│   │   │   │   ├── __init__.py
│   │   │   │   ├── knowledge.py
│   │   │   │   ├── repository.py
│   │   │   │   ├── router.py
│   │   │   │   ├── schemas.py
│   │   │   │   └── service.py
│   │   │   └── __init__.py
│   │   ├── __init__.py
│   │   └── main.py
│   ├── data
│   │   └── knowledge_base.json
│   ├── scripts
│   │   ├── generate_embeddings.py
│   │   └── test_semantic_search.py
│   ├── tests
│   │   ├── __init__.py
│   │   ├── test_assistant_service.py
│   │   └── test_llm.py
│   ├── alembic.ini
│   ├── requirements.txt
├── frontend
│   ├── public
│   │   ├── favicon.svg
│   │   └── icons.svg
│   ├── src
│   │   ├── assets
│   │   │   ├── hero.png
│   │   │   ├── react.svg
│   │   │   └── vite.svg
│   │   ├── App.css
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   ├── eslint.config.js
│   ├── .gitignore
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── README.md
│   └── vite.config.js
├── .env
├── .gitignore
└── README.md


```

## Backend

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install backend dependencies:

```bash
pip install -r backend/requirements.txt
```

Configure the LLM in `.env`.

Start the backend from the project root:

```bash
uvicorn backend.app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Health check:

```text
http://127.0.0.1:8000/api/v1/health
```

## Frontend

Install dependencies:

```bash
cd frontend
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

## API

### Health check

```http
GET /api/v1/health
```

### Customer message

```http
POST /api/v1/chat
Content-Type: application/json
```

Request:

```json
{
  "message": "Здравствуйте! Что можно предложить дополнительно к O-complex Clean?"
}
```

Response:

```json
{
  "customer_reply": "Здравствуйте! Дополнительно к O-complex Clean можно рассмотреть O-complex Balance.",
  "manager_hint": "К O-complex Clean предложить O-complex Balance."
}
```
