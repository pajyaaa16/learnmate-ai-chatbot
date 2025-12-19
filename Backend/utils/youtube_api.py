import os
import requests
from datetime import datetime

YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
YOUTUBE_VIDEO_URL = "https://www.googleapis.com/youtube/v3/videos"


class YouTubeAPI:
    def __init__(self):
        self.api_key = os.getenv("YOUTUBE_API_KEY")

    def search_tutorials(self, query, max_results=10):
        if not self.api_key:
            raise ValueError("YouTube API key missing")

        search_params = {
            "part": "snippet",
            "q": query,
            "type": "video",
            "maxResults": max_results,
            "key": self.api_key
        }

        search_response = requests.get(YOUTUBE_SEARCH_URL, params=search_params).json()
        video_items = search_response.get("items", [])

        video_ids = [item["id"]["videoId"] for item in video_items]

        stats_params = {
            "part": "statistics",
            "id": ",".join(video_ids),
            "key": self.api_key
        }

        stats_response = requests.get(YOUTUBE_VIDEO_URL, params=stats_params).json()
        stats_map = {
            item["id"]: int(item["statistics"].get("viewCount", 0))
            for item in stats_response.get("items", [])
        }

        results = []
        for item in video_items:
            vid = item["id"]["videoId"]
            snippet = item["snippet"]

            results.append({
                "title": snippet["title"],
                "video_id": vid,
                "url": f"https://www.youtube.com/watch?v={vid}",
                "views": stats_map.get(vid, 0),
                "published_at": datetime.strptime(
                    snippet["publishedAt"], "%Y-%m-%dT%H:%M:%SZ"
                )
            })

        return results
