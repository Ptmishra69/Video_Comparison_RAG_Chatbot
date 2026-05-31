from datetime import datetime
from typing import List
from pydantic import BaseModel, Field

class Video(BaseModel):
    video_id: str = Field(..., description="Unique identifier for the video")
    platform: str = Field(..., description="Platform: 'youtube' or 'instagram'")
    url: str = Field(..., description="Original URL of the video")
    creator: str = Field(..., description="Name or handle of the creator")
    followers: int = Field(0, description="Follower/subscriber count")
    views: int = Field(0, description="Total view count")
    likes: int = Field(0, description="Total like count")
    comments: int = Field(0, description="Total comment count")
    hashtags: List[str] = Field(default_factory=list, description="List of hashtags used")
    duration: str = Field(..., description="Duration of the video (e.g., 'HH:MM:SS')")
    upload_date: datetime = Field(..., description="Upload date and time")
    engagement_rate: float = Field(0.0, description="Calculated engagement rate")
    transcript: str = Field(..., description="Full text transcript of the video")

class TranscriptChunk(BaseModel):
    chunk_id: str = Field(..., description="Unique identifier for the chunk")
    video_id: str = Field(..., description="Associated video ID")
    content: str = Field(..., description="Text content of the chunk")
    chunk_index: int = Field(..., description="Sequential index of the chunk")
    metadata: dict = Field(default_factory=dict, description="Additional chunk metadata (e.g., timestamps)")

class ChatSession(BaseModel):
    session_id: str = Field(..., description="Unique identifier for the chat session")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class ChatMessage(BaseModel):
    message_id: str = Field(..., description="Unique identifier for the message")
    session_id: str = Field(..., description="Associated chat session ID")
    role: str = Field(..., description="'user' or 'assistant'")
    content: str = Field(..., description="Text content of the message")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class VideoComparison(BaseModel):
    comparison_id: str = Field(..., description="Unique identifier for the comparison")
    video_a: Video = Field(..., description="First video (e.g., YouTube)")
    video_b: Video = Field(..., description="Second video (e.g., Instagram Reel)")
