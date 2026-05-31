import yt_dlp
import logging
from fastapi import HTTPException
import re

logger = logging.getLogger(__name__)

class InstagramService:
    def __init__(self):
        # yt-dlp config optimized for instagram
        self.ydl_opts = {
            'quiet': True,
            'skip_download': True,
            'extract_flat': False,
        }

    def _extract_video_id(self, url: str) -> str:
        match = re.search(r"reel/([^/?]+)", url)
        if match:
            return match.group(1)
        return "unknown_ig_id"

    def extract_metadata(self, url: str) -> dict:
        logger.info(f"instagram extraction started for: {url}")
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                video_id = info.get("id") or self._extract_video_id(url)
                
                return {
                    "video_id": video_id,
                    "platform": "instagram",
                    "url": url,
                    "creator": info.get("uploader") or info.get("channel", "unknown"),
                    "followers": 0, # Hard to get reliably without login
                    "likes": info.get("like_count", 0),
                    "comments": info.get("comment_count", 0),
                    "hashtags": info.get("tags", []),
                    "duration": str(info.get("duration", 0)),
                    "upload_date": info.get("upload_date", ""),
                    "thumbnail": info.get("thumbnail", ""),
                    "title": info.get("title", ""),
                }
        except yt_dlp.utils.DownloadError as e:
            logger.error(f"Instagram download error (often rate-limit or login required): {e}")
            # Mock data fallback if requested, but requirement is "No hardcoded data."
            # Since IG blocks often, we raise an appropriate error.
            raise HTTPException(status_code=400, detail=f"Instagram extraction failed: {str(e)}")
        except Exception as e:
            logger.error(f"Error extracting metadata from Instagram: {e}")
            raise HTTPException(status_code=400, detail=f"Instagram extraction failed: {str(e)}")

    def normalize_response(self, url: str) -> dict:
        try:
            metadata = self.extract_metadata(url)
            logger.info("instagram extraction completed")
            return metadata
        except HTTPException as e:
            raise e
        except Exception as e:
            logger.error(f"Instagram processing error: {e}")
            raise HTTPException(status_code=400, detail=str(e))
