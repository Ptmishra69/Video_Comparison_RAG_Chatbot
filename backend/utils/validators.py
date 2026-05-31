import re

def is_valid_youtube_url(url: str) -> bool:
    return bool(re.search(r"(youtube\.com|youtu\.be)", url))

def is_valid_instagram_url(url: str) -> bool:
    return bool(re.search(r"instagram\.com/reel/", url))
