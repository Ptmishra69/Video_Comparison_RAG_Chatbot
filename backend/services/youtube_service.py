import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import TextFormatter
import logging
import re
from fastapi import HTTPException

logger = logging.getLogger(__name__)

class YouTubeService:
    def __init__(self):
        self.ydl_opts = {
            'quiet': True,
            'skip_download': True,
            'extract_flat': False,
        }

    def _extract_video_id(self, url: str) -> str:
        # Simple extraction for demo purposes
        match = re.search(r"(?:v=|youtu\.be/)([^&]+)", url)
        if match:
            return match.group(1)
        raise ValueError("Could not extract video ID from URL")

    def extract_metadata(self, url: str) -> dict:
        logger.info(f"youtube extraction started for: {url}")
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                return {
                    "video_id": info.get("id"),
                    "platform": "youtube",
                    "url": url,
                    "title": info.get("title", ""),
                    "creator": info.get("uploader", ""),
                    "views": info.get("view_count", 0),
                    "likes": info.get("like_count", 0),
                    "duration": str(info.get("duration", 0)), # keeping simple
                    "upload_date": info.get("upload_date", ""),
                    "thumbnail": info.get("thumbnail", ""),
                }
        except Exception as e:
            logger.error(f"Error extracting metadata from YouTube: {e}")
            raise HTTPException(status_code=400, detail=f"YouTube metadata extraction failed: {str(e)}")

    def extract_transcript(self, video_id: str) -> str:
        try:
            transcript = YouTubeTranscriptApi.get_transcript(video_id)
            formatter = TextFormatter()
            text_formatted = formatter.format_transcript(transcript)
            return text_formatted
        except Exception as e:
            logger.warning(f"Failed to fetch transcript for {video_id}: {e}")
            return "Transcript unavailable"

    def normalize_response(self, url: str) -> dict:
        try:
            metadata = self.extract_metadata(url)
            video_id = metadata["video_id"] or self._extract_video_id(url)
            transcript = self.extract_transcript(video_id)
            
            metadata["transcript"] = transcript
            logger.info("youtube extraction completed")
            return metadata
        except Exception as e:
            logger.error(f"YouTube processing error: {e}")
            raise HTTPException(status_code=400, detail=str(e))
