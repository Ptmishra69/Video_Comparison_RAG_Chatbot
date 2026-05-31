export interface VideoMetadata {
    video_id: string;
    platform: string;
    url: string;
    creator: string;
    followers: number;
    views: number;
    likes: number;
    comments: number;
    hashtags: string[];
    duration: string;
    upload_date: string;
    thumbnail: string;
    transcript?: string;
    title?: string;
}

export interface IngestResponse {
    status: string;
    videos: VideoMetadata[];
}

export async function ingestVideos(youtubeUrl: string, instagramUrl: string): Promise<IngestResponse> {
    const response = await fetch('http://localhost:8000/api/v1/ingest', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            youtube_url: youtubeUrl,
            instagram_url: instagramUrl,
        }),
    });

    if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || 'An error occurred during ingestion');
    }

    return response.json();
}
