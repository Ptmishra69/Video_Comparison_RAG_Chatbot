# Folder Structure

```text
social-video-rag/
├── frontend/                 # Next.js application
│   ├── app/                  # App router pages and layouts
│   ├── components/           # Reusable React components (UI and layout)
│   ├── lib/                  # Utility functions and shared frontend logic
│   ├── hooks/                # Custom React hooks (e.g., useChat, useIngest)
│   ├── services/             # API client services communicating with FastAPI
│   └── types/                # TypeScript interfaces and type definitions
├── backend/                  # FastAPI application
│   ├── api/                  # API routers (endpoints)
│   │   └── v1/               # API version 1
│   ├── core/                 # Core configuration (settings, security, logging)
│   ├── services/             # Business logic (video processing, transcription)
│   ├── models/               # Domain models
│   │   ├── domain.py         # Pydantic schema definitions
│   │   └── orm.py            # SQLAlchemy ORM models
│   ├── graph/                # LangGraph orchestration logic
│   │   ├── nodes/            # LangGraph nodes
│   │   ├── edges/            # LangGraph edge logic
│   │   └── state.py          # Graph state definitions
│   ├── db/                   # Database connection and migrations (Alembic)
│   ├── vector_store/         # Qdrant integration and embedding logic
│   ├── utils/                # Helper functions
│   └── tests/                # Pytest test suite
├── docs/                     # Project documentation
│   ├── architecture.md
│   ├── api_contracts.md
│   ├── database_schema.md
│   ├── engineering_roadmap.md
│   ├── engineering_standards.md
│   └── folder_structure.md
├── screenshots/              # UI screenshots for documentation
├── .gitignore                # Git ignore rules
├── .env.example              # Example environment variables
└── README.md                 # Project overview and quickstart
```
