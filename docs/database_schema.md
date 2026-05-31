# Database Design

## Tables

### `videos`
Stores metadata for ingested videos.
- `video_id` (VARCHAR, Primary Key)
- `platform` (VARCHAR) - e.g., 'youtube', 'instagram'
- `url` (VARCHAR, Unique)
- `creator` (VARCHAR)
- `followers` (INT)
- `views` (INT)
- `likes` (INT)
- `comments` (INT)
- `hashtags` (JSONB)
- `duration` (VARCHAR)
- `upload_date` (TIMESTAMP)
- `engagement_rate` (FLOAT)
- `transcript` (TEXT)

**Indexes**:
- Index on `platform` for quick filtering.
- Unique Index on `url` to prevent duplicate ingestion.

### `chat_sessions`
Tracks active comparison chat sessions.
- `session_id` (VARCHAR, Primary Key)
- `created_at` (TIMESTAMP, Default NOW())
- `updated_at` (TIMESTAMP, Default NOW())

### `chat_messages`
Stores conversation history for memory and context.
- `message_id` (VARCHAR, Primary Key)
- `session_id` (VARCHAR, Foreign Key to `chat_sessions.session_id`)
- `role` (VARCHAR) - 'user' or 'assistant'
- `content` (TEXT)
- `timestamp` (TIMESTAMP, Default NOW())

**Indexes**:
- Index on `session_id` to quickly load chat history.

## Reasoning
- Relational data (metadata, chat history) is best suited for PostgreSQL.
- Vector data (embeddings) is stored in Qdrant, referencing the `video_id` from PostgreSQL.
- JSONB is used for `hashtags` to allow flexible querying without needing a separate join table.
