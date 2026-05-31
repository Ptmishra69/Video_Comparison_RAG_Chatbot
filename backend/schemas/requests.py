from pydantic import BaseModel, HttpUrl, Field, field_validator
import re

class IngestRequest(BaseModel):
    youtube_url: str = Field(..., description="YouTube video URL")
    instagram_url: str = Field(..., description="Instagram Reel URL")

    @field_validator("youtube_url")
    def validate_youtube_url(cls, v):
        if not v.strip():
            raise ValueError("YouTube URL cannot be empty")
        if not re.search(r"(youtube\.com|youtu\.be)", v):
            raise ValueError("Invalid YouTube URL")
        return v

    @field_validator("instagram_url")
    def validate_instagram_url(cls, v):
        if not v.strip():
            raise ValueError("Instagram URL cannot be empty")
        if not re.search(r"instagram\.com/reel/", v):
            raise ValueError("Invalid Instagram Reel URL")
        return v
