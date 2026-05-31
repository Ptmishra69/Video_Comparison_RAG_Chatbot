from pydantic import BaseModel
from typing import List, Optional

class VideoMetadataResponse(BaseModel):
    video_id: str
    platform: str
    url: str
    creator: str
    followers: int = 0
    views: int = 0
    likes: int = 0
    comments: int = 0
    hashtags: List[str] = []
    duration: str
    upload_date: str
    thumbnail: str
    transcript: Optional[str] = None
    title: Optional[str] = None

class IngestResponse(BaseModel):
    status: str
    videos: List[VideoMetadataResponse]

class ErrorResponse(BaseModel):
    status: str
    message: str
