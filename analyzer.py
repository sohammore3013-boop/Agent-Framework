from collections import Counter


def calculate_basic_trends(papers, news):
    """
    Simple keyword-based trend detector.
    """

    text = ""

    for paper in papers:
        text += " " + paper.get("title", "")
        text += " " + paper.get("summary", "")

    for article in news:
        text += " " + article.get("title", "")
        text += " " + article.get("description", "")

    text = text.lower()

    keywords = [
        "ai agents",
        "artificial intelligence",
        "machine learning",
        "large language model",
        "llm",
        "rag",
        "generative ai",
        "multimodal",
        "robotics",
        "computer vision",
        "reinforcement learning"
    ]

    results = {}

    for keyword in keywords:
        results[keyword] = text.count(keyword)

    results = dict(
        sorted(
            results.items(),
            key=lambda item: item[1],
            reverse=True
        )
    )

    return results
