# Engineering Roadmap

## Day 1: Video Ingestion
**Goals**: Build the data ingestion pipeline for YouTube and Instagram.
**Deliverables**:
- `/api/v1/ingest` endpoint scaffolding.
- Integration with `yt-dlp` or API clients for metadata and audio extraction.
- Audio transcription using Whisper or direct caption extraction.
**Risks**: Instagram scraping can be heavily rate-limited.
**Testing Strategy**: Unit tests for metadata extraction; mock API responses to avoid rate limits during CI.

## Day 2: Transcript Processing + Embeddings
**Goals**: Chunk transcripts and generate vector embeddings.
**Deliverables**:
- Text chunking utility (e.g., recursive character text splitter).
- Integration with OpenAI `text-embedding-3-small`.
- Qdrant connection and upsert logic.
**Risks**: Optimal chunk size requires tuning for RAG quality.
**Testing Strategy**: Verify chunk overlap boundaries and ensure Qdrant upserts successfully in an integration test.

## Day 3: RAG Implementation
**Goals**: Build the LangGraph orchestration and retrieval logic.
**Deliverables**:
- LangGraph nodes for query formulation, retrieval, and generation.
- Prompt engineering for `gpt-4o-mini` video comparison.
- Basic `/api/v1/chat` endpoint.
**Risks**: LLM hallucinations or failure to compare videos accurately.
**Testing Strategy**: Evaluate retrieval accuracy using a golden dataset of test questions.

## Day 4: Streaming + Memory + Citations
**Goals**: Enhance chat with real-time feedback and context.
**Deliverables**:
- Update `/api/v1/chat` to use Server-Sent Events (SSE).
- Implement conversational memory storing history in `chat_messages`.
- Extract and format source citations from Qdrant metadata.
**Risks**: Streaming adds complexity to client-side error handling.
**Testing Strategy**: Manual testing of streaming UI and unit tests for memory extraction.

## Day 5: Frontend Polish + Deployment
**Goals**: Finalize Next.js UI and deploy.
**Deliverables**:
- Beautiful UI for video comparison and chat interface.
- Dockerize FastAPI and Next.js.
- Setup CI/CD and deploy (e.g., Vercel + Render).
**Risks**: Deployment environment variables and network configurations.
**Testing Strategy**: End-to-end testing of the complete user flow in a staging environment.
