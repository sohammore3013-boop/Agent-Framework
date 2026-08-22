import requests


# ============================================================
# OLLAMA CONFIGURATION
# ============================================================

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_MODEL = "gemma3:4b"


# ============================================================
# OLLAMA AI FUNCTION
# ============================================================

def ask_ollama(prompt):
    """
    Send a prompt to the local Ollama AI model.
    """

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        response.raise_for_status()

        data = response.json()

        return data.get(
            "response",
            ""
        )

    except requests.exceptions.ConnectionError:

        return (
            "ERROR: Ollama is not running. "
            "Please make sure the Ollama service is active."
        )

    except requests.exceptions.Timeout:

        return (
            "ERROR: Ollama took too long to respond."
        )

    except Exception as e:

        return f"ERROR: {e}"


# ============================================================
# INTELLIGENCE ANALYSIS
# ============================================================

def analyze_information(
    topic,
    competitors,
    papers,
    news
):
    """
    Analyze research papers and competitor news
    using the local Ollama AI model.
    """

    # --------------------------------------------------------
    # Research information
    # --------------------------------------------------------

    paper_text = ""

    for paper in papers:

        paper_text += f"""
TITLE: {paper.get('title', 'Unknown')}

AUTHORS:
{', '.join(paper.get('authors', []))}

DATE:
{paper.get('published', 'Unknown')}

SUMMARY:
{paper.get('summary', 'No summary available')}

SOURCE:
{paper.get('url', 'No URL')}

--------------------------------
"""

    # --------------------------------------------------------
    # News information
    # --------------------------------------------------------

    news_text = ""

    for article in news:

        news_text += f"""
TITLE:
{article.get('title', 'Unknown')}

SOURCE:
{article.get('source', 'Unknown')}

DATE:
{article.get('published', 'Unknown')}

DESCRIPTION:
{article.get('description', 'No description available')}

URL:
{article.get('url', 'No URL')}

--------------------------------
"""

    # --------------------------------------------------------
    # AI Prompt
    # --------------------------------------------------------

    prompt = f"""
You are an AI research and competitive intelligence analyst.

You are part of a multi-agent intelligence system.

Your job is to analyze information collected by
specialized Research and Competitor agents.

==================================================
MONITORING TARGET
==================================================

Research Topic:
{topic}

Competitors:
{', '.join(competitors)}

==================================================
RESEARCH PAPERS
==================================================

{paper_text}

==================================================
COMPETITOR / INDUSTRY NEWS
==================================================

{news_text}

==================================================
TASK
==================================================

Analyze the provided information and create a concise
executive intelligence report.

Your report MUST contain:

1. Executive Summary

2. Important Research Developments

3. Emerging Trends

4. Competitor Activity

5. Competitive Threats

6. Opportunities

7. Recommended Actions

==================================================
IMPORTANT RULES
==================================================

- Do NOT invent facts.
- Use ONLY information provided above.
- Clearly distinguish facts from recommendations.
- If information is insufficient, say so.
- Keep the report concise and useful for executives.
- Focus on actionable intelligence.
"""

    # --------------------------------------------------------
    # Call Ollama
    # --------------------------------------------------------

    result = ask_ollama(prompt)

    # --------------------------------------------------------
    # Handle errors
    # --------------------------------------------------------

    if result.startswith("ERROR:"):

        return {
            "error": result
        }

    # --------------------------------------------------------
    # Return report
    # --------------------------------------------------------

    return {
        "report": result
    }


# ============================================================
# ASK AGENT
# ============================================================

def ask_agent(
    question,
    context
):
    """
    Answer a user's strategic question using
    the collected intelligence and memory.
    """

    prompt = f"""
You are an AI competitive intelligence assistant.

You are operating as part of an autonomous
multi-agent intelligence system.

Use ONLY the intelligence provided below.

==================================================
COLLECTED INTELLIGENCE
==================================================

{context}

==================================================
USER QUESTION
==================================================

{question}

==================================================
INSTRUCTIONS
==================================================

Give a useful and concise answer.

Use previous conversation context when relevant.

Do NOT invent information.

If the provided intelligence does not contain
enough information to answer the question,
clearly say that more information is required.

Focus on strategic and actionable insights.
"""

    result = ask_ollama(prompt)

    return result
