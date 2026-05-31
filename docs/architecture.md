# System Architecture

## 1. User Flow

1. **User submits**: YouTube URL and Instagram Reel URL via the Next.js frontend.
2. **Backend ingestion**: Frontend calls the FastAPI `/api/v1/ingest` endpoint.
3. **Metadata extraction**: Backend extracts video metadata (creator, views, likes, etc.) from both platforms.
4. **Transcript extraction**: Backend downloads and extracts the audio/transcripts.
5. **Chunking**: Transcripts are chunked into logical segments.
6. **Embeddings**: `text-embedding-3-small` creates vector embeddings for each chunk.
7. **Qdrant**: Embeddings and chunk metadata are upserted into the Qdrant vector database.
8. **LangGraph**: Once ingested, the user asks a question. LangGraph orchestrates the retrieval and reasoning workflow.
9. **LLM**: LangGraph calls `gpt-4o-mini` with the retrieved context and user question.
10. **Streaming response**: FastAPI streams the LLM response back to the Next.js frontend via Server-Sent Events (SSE) or WebSockets.

## 2. Service Responsibilities

- **Frontend (Next.js)**: Provides the user interface for submitting URLs, displaying video metadata, and chatting with the AI. Manages chat state and renders streaming responses.
- **Backend (FastAPI)**: Serves as the central API gateway. Handles video downloading, coordinates transcription, manages relational data, and exposes the LangGraph chat endpoints.
- **LangGraph**: Orchestrates the RAG workflow. Decides when to query Qdrant, how to formulate search queries, and how to synthesize the final comparison.
- **Qdrant**: High-performance vector database responsible for storing and retrieving transcript chunk embeddings via similarity search.
- **PostgreSQL**: Relational database storing structured video metadata, chat sessions, and message history.
- **OpenAI**: Provides embedding models (`text-embedding-3-small`) for vectorization and LLMs (`gpt-4o-mini`) for reasoning and chat generation.

## 3. Data Flow

1. **Ingestion Flow**: URL -> FastAPI -> Metadata/Transcript Service -> Chunker -> OpenAI Embeddings -> Qdrant (Vectors) & PostgreSQL (Metadata).
2. **Query Flow**: User Question -> FastAPI -> LangGraph -> Query Formulation -> Qdrant Retrieval -> Context Assembly -> OpenAI LLM -> FastAPI (Stream) -> Next.js (UI).
