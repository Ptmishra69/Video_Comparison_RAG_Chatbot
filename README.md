# Social Media Video Comparison RAG Chatbot

A production-quality RAG application for comparing YouTube videos and Instagram Reels.

## Tech Stack
- **Frontend**: Next.js
- **Backend**: FastAPI
- **Orchestration**: LangGraph
- **Embeddings**: OpenAI text-embedding-3-small
- **Vector Database**: Qdrant
- **LLM**: GPT-4o-mini
- **Storage**: PostgreSQL

## Documentation
- [Architecture](docs/architecture.md)
- [API Contracts](docs/api_contracts.md)
- [Database Schema](docs/database_schema.md)
- [Engineering Standards](docs/engineering_standards.md)
- [Roadmap](docs/engineering_roadmap.md)
- [Folder Structure](docs/folder_structure.md)

## Quickstart
1. Set up your `.env` based on `.env.example`.
2. Backend:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```
3. Frontend:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

## Day 1 Features
- **Video Ingestion System**: Built a complete data ingestion pipeline for YouTube and Instagram Reels.
- **Frontend URL Input**: A Next.js UI component with validation and loading states to enter and analyze URLs.
- **Backend Services**: FastAPI backend using `yt-dlp` and `youtube-transcript-api` to robustly extract metadata (views, likes, etc.) and complete YouTube transcripts.
- **Normalized Response Format**: Returns a unified JSON schema for both platforms to easily supply to the LangGraph pipeline.

## Known Limitations
- Instagram scraping via `yt-dlp` is very restricted and may frequently hit rate limits or login walls. Fallback strategies using official APIs or apify are recommended for high scale.
