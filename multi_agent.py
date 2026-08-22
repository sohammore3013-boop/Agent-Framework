from research import search_research
from news import search_news
from ai_agent import ask_ollama


# ============================================================
# RESEARCH AGENT
# ============================================================

def run_research_agent(topic, papers):
    """
    Research Agent analyzes scientific research
    collected by the research tool.
    """

    paper_text = ""

    for paper in papers:

        paper_text += f"""
TITLE:
{paper.get("title", "Unknown")}

AUTHORS:
{", ".join(paper.get("authors", []))}

PUBLISHED:
{paper.get("published", "Unknown")}

SUMMARY:
{paper.get("summary", "No summary available")}

SOURCE:
{paper.get("url", "")}

----------------------------------------
"""

    prompt = f"""
You are the Research Agent in a multi-agent
competitive intelligence system.

Your responsibility is to analyze scientific
research related to the following topic:

TOPIC:
{topic}

The following papers were collected from
the research database:

{paper_text}

Analyze ONLY the information provided above.

Identify:

1. Important research developments
2. Emerging technologies
3. Important research trends
4. Potential research opportunities

Do not invent papers, researchers, companies,
or facts.

If the information is insufficient, say so.

Provide concise strategic research intelligence.
"""

    return ask_ollama(prompt)


# ============================================================
# COMPETITOR AGENT
# ============================================================

def run_competitor_agent(
    topic,
    competitors,
    news
):
    """
    Competitor Agent analyzes industry news and
    competitor activity.
    """

    news_text = ""

    for article in news:

        news_text += f"""
TITLE:
{article.get("title", "Unknown")}

SOURCE:
{article.get("source", "Unknown")}

PUBLISHED:
{article.get("published", "Unknown")}

DESCRIPTION:
{article.get("description", "No description")}

URL:
{article.get("url", "")}

----------------------------------------
"""

    prompt = f"""
You are the Competitor Intelligence Agent
in a multi-agent competitive intelligence system.

TOPIC:
{topic}

COMPETITORS:
{", ".join(competitors)}

The following industry news articles were collected:

{news_text}

Analyze ONLY the information provided above.

Identify:

1. Important competitor activities
2. Product or technology directions
3. Competitive threats
4. Potential opportunities
5. Strategic areas to monitor

Do not invent facts.

If an article does not contain enough information,
do not make assumptions.

Provide concise strategic competitor intelligence.
"""

    return ask_ollama(prompt)


# ============================================================
# ORCHESTRATOR AGENT
# ============================================================

def run_orchestrator(
    topic,
    competitors
):
    """
    Orchestrator decides which specialized agents
    should participate.
    """

    decision = {
        "use_research": True,
        "use_competitor": True,
        "reason": (
            "The request involves both scientific "
            "research monitoring and competitor "
            "intelligence, so both specialized agents "
            "are required."
        )
    }

    return decision


# ============================================================
# INTELLIGENCE AGENT
# ============================================================

def run_intelligence_agent(
    topic,
    competitors,
    research_data,
    competitor_data
):
    """
    Intelligence Agent combines Research Agent
    and Competitor Agent outputs.
    """

    prompt = f"""
You are the final Intelligence Agent in a
multi-agent competitive intelligence system.

Your responsibility is to combine the outputs
of the Research Agent and Competitor Agent and
produce a concise executive intelligence report.

==================================================
MONITORING TOPIC
==================================================

{topic}

==================================================
MONITORED COMPETITORS
==================================================

{", ".join(competitors)}

==================================================
RESEARCH AGENT OUTPUT
==================================================

{research_data}

==================================================
COMPETITOR AGENT OUTPUT
==================================================

{competitor_data}

==================================================
REPORT FORMAT
==================================================

Create a concise report containing:

1. Executive Summary

2. Important Research Developments

3. Emerging Trends

4. Competitor Activity

5. Competitive Threats

6. Opportunities

7. Recommended Actions

==================================================
RULES
==================================================

- Use only the information provided.
- Do not invent facts.
- Clearly distinguish facts from recommendations.
- If evidence is insufficient, say so.
- Focus on actionable strategic intelligence.
- Keep the report concise and executive-friendly.
"""

    return ask_ollama(prompt)


# ============================================================
# MAIN MULTI-AGENT SYSTEM
# ============================================================

def run_multi_agent_system(
    topic,
    competitors
):
    """
    Main multi-agent orchestration system.

    Workflow:

    User
      ↓
    Orchestrator
      ↓
    ┌───────────────────────┐
    │                       │
    ▼                       ▼
    Research Agent      Competitor Agent
    │                       │
    ▼                       ▼
    arXiv                 NewsAPI
    │                       │
    └───────────┬───────────┘
                ▼
        Intelligence Agent
                ↓
          Final Report
    """

    activity = []

    # ========================================================
    # STEP 1 — ORCHESTRATOR
    # ========================================================

    decision = run_orchestrator(
        topic,
        competitors
    )

    activity.append(
        "🤖 Orchestrator Agent: "
        "Workflow planned."
    )

    # ========================================================
    # STEP 2 — COLLECT RESEARCH DATA
    # ========================================================

    papers = search_research(
        topic,
        max_results=8
    )

    activity.append(
        f"📚 Research Tool: "
        f"Collected {len(papers)} research papers."
    )

    # ========================================================
    # STEP 3 — COLLECT NEWS DATA
    # ========================================================

    search_query = topic

    if competitors:

        search_query += " " + " OR ".join(
            competitors
        )

    news = search_news(
        search_query,
        max_results=8
    )

    activity.append(
        f"📰 News Tool: "
        f"Collected {len(news)} news articles."
    )

    # ========================================================
    # STEP 4 — RESEARCH AGENT
    # ========================================================

    research_output = run_research_agent(
        topic,
        papers
    )

    activity.append(
        "🔬 Research Agent: "
        "Scientific intelligence analyzed."
    )

    # ========================================================
    # STEP 5 — COMPETITOR AGENT
    # ========================================================

    competitor_output = run_competitor_agent(
        topic,
        competitors,
        news
    )

    activity.append(
        "🏢 Competitor Agent: "
        "Competitor intelligence analyzed."
    )

    # ========================================================
    # STEP 6 — INTELLIGENCE AGENT
    # ========================================================

    final_report = run_intelligence_agent(
        topic,
        competitors,
        research_output,
        competitor_output
    )

    activity.append(
        "🧠 Intelligence Agent: "
        "Executive intelligence report generated."
    )

    # ========================================================
    # RETURN COMPLETE RESULT
    # ========================================================

    return {
        "report": final_report,

        "research": {
            "papers": papers
        },

        "competitor": {
            "news": news
        },

        "activity": activity,

        "decision": decision
    }
