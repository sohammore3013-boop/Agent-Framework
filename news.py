import os
import requests


def search_news(query, max_results=8):
    """
    Search recent news using NewsAPI.
    """

    api_key = os.getenv("NEWS_API_KEY")

    if not api_key:
        return [{
            "title": "News API key not configured",
            "description": "Add NEWS_API_KEY to your .env file.",
            "source": "System",
            "published": "",
            "url": ""
        }]

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": query,
        "sortBy": "publishedAt",
        "language": "en",
        "pageSize": max_results,
        "apiKey": api_key
    }

    try:
        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()

        data = response.json()

        articles = []

        for article in data.get("articles", []):
            articles.append({
                "title": article.get("title", ""),
                "description": article.get("description", ""),
                "source": article.get("source", {}).get("name", ""),
                "published": article.get("publishedAt", ""),
                "url": article.get("url", "")
            })

        return articles

    except Exception as e:
        print("News search error:", e)
        return []
