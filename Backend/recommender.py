from utils.topic_analyzer import TopicAnalyzer
from utils.youtube_api import YouTubeAPI
from utils.image_provider import ImageProvider
from data.fallback_data import FallbackData
from datetime import datetime


class ChatbotRecommender:
    def __init__(self):
        self.topic_analyzer = TopicAnalyzer()
        self.youtube_api = YouTubeAPI()
        self.image_provider = ImageProvider()
        self.fallback_data = FallbackData()

    def get_recommendations(self, user_query):
        topic_info = self.topic_analyzer.analyze_topic(user_query)
        topic = topic_info["topic"]
        is_visual = topic_info["is_visual"]

        videos = self._get_ranked_youtube_videos(user_query)
        resources = self._get_learning_resources(topic)

        # 🔥 FIX: use user_query for images, NOT topic
        images = self._get_images(user_query) if is_visual else []

        summary = self._build_decision_summary(videos, topic)

        return {
            "topic": topic,
            "topic_summary": summary,
            "youtube_tutorials": videos,
            "learning_resources": resources,
            "images": images
        }

    # ------------------ YOUTUBE LOGIC ------------------

    def _get_ranked_youtube_videos(self, query):
        try:
            raw_videos = self.youtube_api.search_tutorials(query, max_results=10)
            scored_videos = []

            for video in raw_videos:
                score = self._calculate_video_score(video, query)
                video["score"] = score
                video["recommendation_reason"] = self._explain_video(video, query)
                scored_videos.append(video)

            scored_videos.sort(key=lambda x: x["score"], reverse=True)
            return scored_videos[:5]

        except Exception as e:
            print("YouTube API failed:", e)
            return self.fallback_data.get_youtube_tutorials(query)

    def _calculate_video_score(self, video, query):
        title = video["title"].lower()
        query_words = query.lower().split()

        keyword_score = sum(1 for word in query_words if word in title)
        popularity_score = min(video.get("views", 0) / 1_000_000, 1)
        recency_score = self._recency_score(video.get("published_at"))

        return (keyword_score * 0.5) + (popularity_score * 0.3) + (recency_score * 0.2)

    def _recency_score(self, published_at):
        if not published_at:
            return 0
        days_old = (datetime.utcnow() - published_at).days
        return max(0, 1 - (days_old / 365))

    def _explain_video(self, video, query):
        return f"Recommended because it closely matches '{query}' and has strong engagement."

    # ------------------ RESOURCES ------------------

    def _get_learning_resources(self, topic):
        return self.fallback_data.get_learning_resources(topic)[:3]

    # ------------------ IMAGES (FIXED) ------------------

    def _get_images(self, query):
        search_query = f"{query} diagram architecture"

        try:
            return self.image_provider.get_images(search_query)
        except Exception as e:
            print("Image API failed:", e)
            return self.fallback_data.get_images(query)

    # ------------------ SUMMARY ------------------

    def _build_decision_summary(self, videos, topic):
        if not videos:
            return f"Here are learning resources to get started with {topic}."

        first = videos[0]["title"]
        return (
            f"The following videos are recommended for learning {topic}. "
            f"The top video, '{first}', is highly relevant and well-suited for understanding the concept. "
            f"Choose based on whether you prefer theory, examples, or hands-on implementation."
        )

