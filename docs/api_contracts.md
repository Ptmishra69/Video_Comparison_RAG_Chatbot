# API Contracts

## 1. Ingest Videos
**POST** `/api/v1/ingest`
**Purpose**: Accept YouTube and Instagram URLs, trigger metadata and transcript extraction, and store embeddings.

**Request**:
```json
{
  "youtube_url": "https://youtube.com/watch?v=...",
  "instagram_url": "https://instagram.com/reel/..."
}
```

**Response (200 OK)**:
```json
{
  "status": "success",
  "comparison_id": "comp_12345abcde"
}
```

**Status Codes**:
- `200 OK`: Ingestion successful.
- `400 Bad Request`: Invalid URLs provided.
- `500 Internal Server Error`: Processing failure.

---

## 2. Chat with AI
**POST** `/api/v1/chat`
**Purpose**: Send a question to the RAG pipeline for a specific session.

**Request**:
```json
{
  "session_id": "sess_98765xyz",
  "question": "How do the hooks differ between these two videos?"
}
```

**Response (200 OK)**:
```json
{
  "answer": "The YouTube video uses a story-based hook, whereas the Instagram Reel uses a fast-paced visual hook...",
  "sources": [
    {"video_id": "yt_123", "timestamp": "0:00-0:15"},
    {"video_id": "ig_456", "timestamp": "0:00-0:05"}
  ]
}
```

**Status Codes**:
- `200 OK`: Answer generated successfully.
- `404 Not Found`: Session ID not found.

---

## 3. Get Video Details
**GET** `/api/v1/video/{id}`
**Purpose**: Retrieve metadata and full transcript for a specific ingested video.

**Response (200 OK)**:
```json
{
  "video_id": "yt_123",
  "platform": "youtube",
  "url": "https://youtube.com/watch?v=...",
  "creator": "TechGuru",
  "followers": 1500000,
  "views": 250000,
  "likes": 15000,
  "comments": 1200,
  "hashtags": ["tech", "review"],
  "duration": "00:10:05",
  "upload_date": "2023-10-01T12:00:00Z",
  "engagement_rate": 0.064,
  "transcript": "Welcome back to the channel..."
}
```

**Status Codes**:
- `200 OK`: Video found.
- `404 Not Found`: Video ID does not exist.

---

## 4. Health Check
**GET** `/api/v1/health`
**Purpose**: Verify backend and database connectivity.

**Response (200 OK)**:
```json
{
  "status": "healthy"
}
```
