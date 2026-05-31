from fastapi import APIRouter, HTTPException
import logging
from ..schemas.requests import IngestRequest
from ..schemas.responses import IngestResponse, VideoMetadataResponse
from ..services.youtube_service import YouTubeService
from ..services.instagram_service import InstagramService

router = APIRouter()
logger = logging.getLogger(__name__)

yt_service = YouTubeService()
ig_service = InstagramService()

@router.post("/ingest", response_model=IngestResponse)
async def ingest_videos(request: IngestRequest):
    logger.info(f"request received for URLs: {request.youtube_url}, {request.instagram_url}")
    
    # 1 & 2. Validations are handled by Pydantic model (IngestRequest)
    if request.youtube_url == request.instagram_url:
        raise HTTPException(status_code=400, detail="Duplicate URLs provided")

    try:
        # Process YouTube URL
        yt_data = yt_service.normalize_response(request.youtube_url)
        
        # Process Instagram URL
        ig_data = ig_service.normalize_response(request.instagram_url)
        
        logger.info("response returned successfully")
        return IngestResponse(
            status="success",
            videos=[
                VideoMetadataResponse(**yt_data),
                VideoMetadataResponse(**ig_data)
            ]
        )
    except HTTPException as e:
        logger.error(f"errors during ingestion: {e.detail}")
        raise e
    except Exception as e:
        logger.error(f"errors during ingestion (unexpected): {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")
