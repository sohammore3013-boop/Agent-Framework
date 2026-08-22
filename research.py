import requests


def search_research(topic, max_results=8):
    """
    Search arXiv for research papers related to the topic.
    """

    url = "https://export.arxiv.org/api/query"

    params = {
        "search_query": f"all:{topic}",
        "start": 0,
        "max_results": max_results,
        "sortBy": "submittedDate",
        "sortOrder": "descending"
    }

    try:
        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()

        # arXiv returns XML
        import feedparser

        feed = feedparser.parse(response.text)

        papers = []

        for entry in feed.entries:
            papers.append({
                "title": entry.get("title", "Unknown title").replace("\n", " "),
                "authors": [
                    author.name
                    for author in entry.get("authors", [])
                ],
                "published": entry.get("published", ""),
                "summary": entry.get("summary", "").replace("\n", " "),
                "url": entry.get("link", "")
            })

        return papers

    except Exception as e:
        print("Research search error:", e)
        return []
