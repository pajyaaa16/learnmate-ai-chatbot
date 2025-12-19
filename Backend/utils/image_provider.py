import os
import requests


class ImageProvider:
    """
    Fetches relevant visual aids using Unsplash API.
    Optimized to prefer educational / diagram-style images
    for AI/ML topics.
    """

    def __init__(self):
        self.api_key = os.getenv("UNSPLASH_ACCESS_KEY")
        self.url = "https://api.unsplash.com/search/photos"

    def get_images(self, topic, per_page=3):
        if not self.api_key:
            raise ValueError("Unsplash API key missing")

        # 🔥 Force educational + diagram intent
        search_query = f"{topic} machine learning diagram architecture"

        print("UNSPLASH QUERY:", search_query)

        params = {
            "query": search_query,
            "per_page": per_page,
            "orientation": "landscape"
        }

        headers = {
            "Authorization": f"Client-ID {self.api_key}"
        }

        response = requests.get(
            self.url,
            params=params,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        results = data.get("results", [])
        print("UNSPLASH RESULTS COUNT:", len(results))

        images = []
        for img in results:
            images.append({
                "url": img["urls"]["regular"],
                "alt": img["alt_description"] or f"{topic} diagram"
            })

        return images[:per_page]
