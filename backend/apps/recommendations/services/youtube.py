import os
import requests
import logging

logger = logging.getLogger(__name__)

FALLBACK_VIDEOS = {
    "python": [
        {"title": "Python for Beginners - Full Course [Programming with Mosh]", "video_url": "https://www.youtube.com/watch?v=_uQrJ0TkZlc", "channel": "Programming with Mosh", "thumbnail": "https://img.youtube.com/vi/_uQrJ0TkZlc/hqdefault.jpg"},
        {"title": "Python for Beginners - Learn Python in 1 Hour", "video_url": "https://www.youtube.com/watch?v=kqtD5eraMx8", "channel": "Programming with Mosh", "thumbnail": "https://img.youtube.com/vi/kqtD5eraMx8/hqdefault.jpg"}
    ],
    "django": [
        {"title": "Django for Beginners - Full Course [freeCodeCamp]", "video_url": "https://www.youtube.com/watch?v=PtQiiknWUcI", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/PtQiiknWUcI/hqdefault.jpg"},
        {"title": "Python Django Tutorial for Beginners", "video_url": "https://www.youtube.com/watch?v=F5mRW0q-A0o", "channel": "Programming with Mosh", "thumbnail": "https://img.youtube.com/vi/F5mRW0q-A0o/hqdefault.jpg"}
    ],
    "react": [
        {"title": "ReactJS Full Course for Beginners - 2024", "video_url": "https://www.youtube.com/watch?v=bMknfKXIFA8", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/bMknfKXIFA8/hqdefault.jpg"},
        {"title": "React Tutorial for Beginners", "video_url": "https://www.youtube.com/watch?v=Ke90Tje7VS0", "channel": "Programming with Mosh", "thumbnail": "https://img.youtube.com/vi/Ke90Tje7VS0/hqdefault.jpg"}
    ],
    "javascript": [
        {"title": "JavaScript Full Course for Beginners", "video_url": "https://www.youtube.com/watch?v=PkZNo7MFNFg", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/PkZNo7MFNFg/hqdefault.jpg"}
    ],
    "typescript": [
        {"title": "TypeScript Tutorial for Beginners", "video_url": "https://www.youtube.com/watch?v=d56mG7DezGs", "channel": "Programming with Mosh", "thumbnail": "https://img.youtube.com/vi/d56mG7DezGs/hqdefault.jpg"}
    ],
    "mysql": [
        {"title": "SQL Tutorial for Beginners [Full Course]", "video_url": "https://www.youtube.com/watch?v=HXV3zeQKqGY", "channel": "Programming with Mosh", "thumbnail": "https://img.youtube.com/vi/HXV3zeQKqGY/hqdefault.jpg"}
    ],
    "postgresql": [
        {"title": "Learn PostgreSQL Tutorial - Full Database Course", "video_url": "https://www.youtube.com/watch?v=qw--VYLgGeg", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/qw--VYLgGeg/hqdefault.jpg"}
    ],
    "mongodb": [
        {"title": "MongoDB Complete Tutorial - Learn MongoDB in 30 Minutes", "video_url": "https://www.youtube.com/watch?v=ofme2o290d4", "channel": "Web Dev Simplified", "thumbnail": "https://img.youtube.com/vi/ofme2o290d4/hqdefault.jpg"}
    ],
    "pandas": [
        {"title": "Pandas Tutorial (Data Analysis with Python)", "video_url": "https://www.youtube.com/watch?v=vmEHCJof1kU", "channel": "Keith Galli", "thumbnail": "https://img.youtube.com/vi/vmEHCJof1kU/hqdefault.jpg"}
    ],
    "numpy": [
        {"title": "NumPy Tutorial - Learn Scientific Computing with Python", "video_url": "https://www.youtube.com/watch?v=QUT1VHiLgKQ", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/QUT1VHiLgKQ/hqdefault.jpg"}
    ],
    "tensorflow": [
        {"title": "TensorFlow 2.0 Complete Course for Beginners", "video_url": "https://www.youtube.com/watch?v=tPYj3fFJGjk", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/tPYj3fFJGjk/hqdefault.jpg"}
    ],
    "keras": [
        {"title": "Deep Learning with Keras - Full Course", "video_url": "https://www.youtube.com/watch?v=qFJeN9V1ZsI", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/qFJeN9V1ZsI/hqdefault.jpg"}
    ],
    "scikit-learn": [
        {"title": "Scikit-Learn Machine Learning Tutorial", "video_url": "https://www.youtube.com/watch?v=0Lt9w-ROKFQ", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/0Lt9w-ROKFQ/hqdefault.jpg"}
    ],
    "docker": [
        {"title": "Docker Tutorial for Beginners [Full Course]", "video_url": "https://www.youtube.com/watch?v=pTFZFxd4hOI", "channel": "Programming with Mosh", "thumbnail": "https://img.youtube.com/vi/pTFZFxd4hOI/hqdefault.jpg"}
    ],
    "git": [
        {"title": "Git and GitHub Tutorial for Beginners", "video_url": "https://www.youtube.com/watch?v=RGOj5yH7evk", "channel": "freeCodeCamp.org", "thumbnail": "https://img.youtube.com/vi/RGOj5yH7evk/hqdefault.jpg"}
    ]
}

def get_youtube_recommendations(skill, limit=3):
    skill_lower = skill.strip().lower()
    api_key = os.environ.get("YOUTUBE_API_KEY")
    if api_key:
        url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            "part": "snippet",
            "q": f"{skill} tutorial",
            "type": "video",
            "maxResults": limit,
            "key": api_key
        }
        try:
            response = requests.get(url, params=params, timeout=5)
            if response.status_code == 200:
                data = response.json()
                items = data.get("items", [])
                videos = []
                for item in items:
                    video_id = item.get("id", {}).get("videoId")
                    snippet = item.get("snippet", {})
                    if video_id:
                        videos.append({
                            "title": snippet.get("title"),
                            "video_url": f"https://www.youtube.com/watch?v={video_id}",
                            "channel": snippet.get("channelTitle"),
                            "thumbnail": snippet.get("thumbnails", {}).get("high", {}).get("url") or f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
                        })
                if videos:
                    return videos
            else:
                logger.warning(f"YouTube API returned status code {response.status_code}")
        except Exception as e:
            logger.error(f"YouTube API query failed: {e}")

    # Fallback to curated lists
    fallback = FALLBACK_VIDEOS.get(skill_lower, [
        {
            "title": f"{skill} Complete Tutorial for Beginners",
            "video_url": f"https://www.youtube.com/results?search_query={skill_lower}+tutorial",
            "channel": "YouTube Search",
            "thumbnail": "https://img.youtube.com/vi/dQw4w9WgXcQ/hqdefault.jpg"
        }
    ])
    return fallback[:limit]
