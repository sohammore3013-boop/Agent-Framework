from typing import TypedDict, List, Any, Annotated
import operator
import os
import json

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from research import search_research
from news import search_news
from ai_agent import ask_ollama


# ============================================================
# SHARED STATE
# ============================================================

class IntelligenceState(TypedDict, total=False):

    topic: str
    competitors: List[str]

    plan: List[str]

    papers: List[dict]
    news: List[dict]

    research_analysis: str
    competitor_analysis: str

    evidence_confidence: float

    evidence_conflicts: Annotated[
        List[str],
        operator.add
    ]

    errors: Annotated[
        List[str],
        operator.add
    ]

    # IMPORTANT:
    # These are separate because research and competitor
    # branches execute in parallel.
    research_resource: int
    competitor_resource: int

    resource_budget: int

    intelligence_report: str

    evaluation_score: float
    evaluation_feedback: str

    iteration: int
    max_iterations: int
    retries: int

    previous_memory: Any

    completed: bool


# ============================================================
# MEMORY
# ============================================================

MEMORY_FILE = "agent_memory.json"


def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return []

    try:

        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except Exception:

        return []


def save_memory(state):

    memory = load_memory()

    memory.append(
        {
            "topic": state.get(
                "topic",
                ""
            ),

            "competitors": state.get(
                "competitors",
                []
            ),

            "confidence": state.get(
                "evidence_confidence",
                0
            ),

            "evaluation": state.get(
                "evaluation_score",
                0
            ),

            "report": state.get(
                "intelligence_report",
                ""
            )
        }
    )

    memory = memory[-10:]

    try:

        with open(
            MEMORY_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                memory,
                file,
                indent=2
            )

    except Exception as e:

        print(
            "Memory save error:",
            e
        )


# ============================================================
# PLANNER
# ============================================================

def planner_node(state):

    print(
        "\n🧠 PLANNER: Creating dynamic plan..."
    )

    topic = state.get(
        "topic",
        ""
    )

    competitors = state.get(
        "competitors",
        []
    )

    memory = load_memory()

    plan = [
        "collect_research",
        "collect_competitor_news",
        "analyze_research",
        "analyze_competitors",
        "evaluate_evidence",
        "generate_intelligence",
        "self_evaluate"
    ]

    if not competitors:

        plan.remove(
            "collect_competitor_news"
        )

        plan.remove(
            "analyze_competitors"
        )

    previous_memory = []

    for item in memory[-3:]:

        if item.get(
            "topic"
        ) == topic:

            previous_memory.append(
                item
            )

    return {

        "plan":
            plan,

        "papers":
            [],

        "news":
            [],

        "research_analysis":
            "",

        "competitor_analysis":
            "",

        "evidence_confidence":
            0.0,

        "evidence_conflicts":
            [],

        "errors":
            [],

        "research_resource":
            0,

        "competitor_resource":
            0,

        "resource_budget":
            20,

        "intelligence_report":
            "",

        "evaluation_score":
            0.0,

        "evaluation_feedback":
            "",

        "iteration":
            state.get(
                "iteration",
                0
            ),

        "max_iterations":
            3,

        "retries":
            0,

        "previous_memory":
            previous_memory,

        "completed":
            False
    }


# ============================================================
# RESEARCH TOOL
# ============================================================

def collect_research_node(state):

    print(
        "🔬 RESEARCH TOOL: Searching arXiv..."
    )

    topic = state.get(
        "topic",
        ""
    )

    try:

        papers = search_research(
            topic,
            max_results=8
        )

        print(
            f"   Found {len(papers)} research papers."
        )

        return {

            "papers":
                papers,

            "research_resource":
                4
        }

    except Exception as e:

        print(
            "   ❌ Research tool failed:",
            e
        )

        return {

            "papers":
                [],

            "research_resource":
                4,

            "errors": [
                f"Research tool failed: {str(e)}"
            ]
        }


# ============================================================
# COMPETITOR / NEWS TOOL
# ============================================================

def collect_competitor_news_node(state):

    print(
        "🏢 COMPETITOR TOOL: Searching NewsAPI..."
    )

    topic = state.get(
        "topic",
        ""
    )

    competitors = state.get(
        "competitors",
        []
    )

    try:

        query = topic

        if competitors:

            query += " " + " OR ".join(
                competitors
            )

        news = search_news(
            query,
            max_results=8
        )

        print(
            f"   Found {len(news)} news articles."
        )

        return {

            "news":
                news,

            "competitor_resource":
                4
        }

    except Exception as e:

        print(
            "   ❌ News tool failed:",
            e
        )

        return {

            "news":
                [],

            "competitor_resource":
                4,

            "errors": [
                f"News tool failed: {str(e)}"
            ]
        }


# ============================================================
# RESEARCH FALLBACK
# ============================================================

def research_fallback_node(state):

    print(
        "🛟 RESEARCH FALLBACK: Using backup evidence..."
    )

    # Local fallback deliberately does NOT call the failed
    # research API again.

    backup_papers = [

        {
            "title":
                "Fallback Research Evidence",

            "authors":
                [
                    "Local Recovery Dataset"
                ],

            "published":
                "2026",

            "summary":
                (
                    "Fallback evidence activated because "
                    "the primary research source was unavailable. "
                    "This evidence is marked as low-confidence "
                    "recovery data."
                ),

            "url":
                ""
        }

    ]

    print(
        "   Fallback recovered 1 research item."
    )

    return {

        "papers":
            backup_papers,

        "research_resource":
            2,

        "errors": [
            "Primary research tool failed; "
            "local fallback evidence used."
        ]
    }


# ============================================================
# NEWS FALLBACK
# ============================================================

def news_fallback_node(state):

    print(
        "🛟 NEWS FALLBACK: Using backup evidence..."
    )

    backup_news = [

        {
            "title":
                "Fallback Industry Intelligence",

            "description":
                (
                    "Fallback evidence activated because "
                    "the primary news source was unavailable."
                ),

            "source":
                "Local Recovery Dataset",

            "published":
                "2026",

            "url":
                ""
        }

    ]

    print(
        "   Fallback recovered 1 news item."
    )

    return {

        "news":
            backup_news,

        "competitor_resource":
            2,

        "errors": [
            "Primary news tool failed; "
            "local fallback evidence used."
        ]
    }


# ============================================================
# RESEARCH AGENT
# ============================================================

def research_agent_node(state):

    print(
        "🔬 RESEARCH AGENT: Analyzing research..."
    )

    topic = state.get(
        "topic",
        ""
    )

    papers = state.get(
        "papers",
        []
    )

    if not papers:

        return {

            "research_analysis":
                (
                    "Insufficient research evidence "
                    "available."
                )
        }

    paper_text = ""

    for paper in papers:

        paper_text += f"""

TITLE:
{paper.get("title", "")}

AUTHORS:
{", ".join(paper.get("authors", []))}

DATE:
{paper.get("published", "")}

SUMMARY:
{paper.get("summary", "")}

SOURCE:
{paper.get("url", "")}

------------------------------
"""

    prompt = f"""
You are the Research Intelligence Agent.

Research topic:

{topic}

Available research evidence:

{paper_text}

Analyze ONLY the provided evidence.

Identify:

1. Important research developments
2. Emerging technologies
3. Important research trends
4. Potential research opportunities

Do not invent facts.

If evidence is weak or incomplete,
clearly state the uncertainty.
"""

    try:

        result = ask_ollama(
            prompt
        )

        return {

            "research_analysis":
                result
        }

    except Exception as e:

        return {

            "research_analysis":
                "",

            "errors": [
                f"Research Agent failed: {str(e)}"
            ]
        }


# ============================================================
# COMPETITOR AGENT
# ============================================================

def competitor_agent_node(state):

    print(
        "🏢 COMPETITOR AGENT: Analyzing competitors..."
    )

    topic = state.get(
        "topic",
        ""
    )

    competitors = state.get(
        "competitors",
        []
    )

    news = state.get(
        "news",
        []
    )

    if not news:

        return {

            "competitor_analysis":
                (
                    "Insufficient competitor "
                    "evidence available."
                )
        }

    news_text = ""

    for article in news:

        news_text += f"""

TITLE:
{article.get("title", "")}

SOURCE:
{article.get("source", "")}

DATE:
{article.get("published", "")}

DESCRIPTION:
{article.get("description", "")}

URL:
{article.get("url", "")}

------------------------------
"""

    prompt = f"""
You are the Competitor Intelligence Agent.

Research topic:

{topic}

Competitors:

{", ".join(competitors)}

Available industry evidence:

{news_text}

Analyze ONLY the provided evidence.

Identify:

1. Important competitor activities
2. Product or technology directions
3. Competitive threats
4. Potential opportunities
5. Strategic areas to monitor

Do not invent facts.

Clearly identify uncertainty.
"""

    try:

        result = ask_ollama(
            prompt
        )

        return {

            "competitor_analysis":
                result
        }

    except Exception as e:

        return {

            "competitor_analysis":
                "",

            "errors": [
                f"Competitor Agent failed: {str(e)}"
            ]
        }


# ============================================================
# JOIN NODE
#
# IMPORTANT:
# Both parallel agents arrive here first.
# This prevents Evidence Judge from executing twice.
# ============================================================

def join_parallel_agents_node(state):

    print(
        "🔗 PARALLEL AGENTS: Results merged."
    )

    return {}


# ============================================================
# EVIDENCE JUDGE
# ============================================================

def evidence_judge_node(state):

    print(
        "🔎 EVIDENCE JUDGE: Evaluating evidence..."
    )

    papers = state.get(
        "papers",
        []
    )

    news = state.get(
        "news",
        []
    )

    research = state.get(
        "research_analysis",
        ""
    )

    competitor = state.get(
        "competitor_analysis",
        ""
    )

    conflicts = []

    if not papers:

        conflicts.append(
            "Research evidence unavailable."
        )

    if not news:

        conflicts.append(
            "Competitor/news evidence unavailable."
        )

    if not research:

        conflicts.append(
            "Research Agent analysis unavailable."
        )

    if not competitor:

        conflicts.append(
            "Competitor Agent analysis unavailable."
        )

    evidence_count = (
        len(papers)
        +
        len(news)
    )

    if evidence_count >= 12:

        confidence = 0.90

    elif evidence_count >= 8:

        confidence = 0.75

    elif evidence_count >= 4:

        confidence = 0.55

    elif evidence_count >= 1:

        confidence = 0.35

    else:

        confidence = 0.15

    confidence -= (
        len(conflicts)
        *
        0.05
    )

    confidence = max(
        0.0,
        min(
            1.0,
            confidence
        )
    )

    print(
        f"   Evidence confidence: {confidence:.2f}"
    )

    return {

        "evidence_confidence":
            confidence,

        "evidence_conflicts":
            conflicts
    }


# ============================================================
# INTELLIGENCE AGENT
# ============================================================

def intelligence_agent_node(state):

    print(
        "🧠 INTELLIGENCE AGENT: Generating report..."
    )

    topic = state.get(
        "topic",
        ""
    )

    competitors = state.get(
        "competitors",
        []
    )

    research = state.get(
        "research_analysis",
        ""
    )

    competitor = state.get(
        "competitor_analysis",
        ""
    )

    confidence = state.get(
        "evidence_confidence",
        0
    )

    conflicts = state.get(
        "evidence_conflicts",
        []
    )

    memory = state.get(
        "previous_memory",
        []
    )

    prompt = f"""
You are the final Intelligence Agent.

Topic:

{topic}

Competitors:

{", ".join(competitors)}

RESEARCH AGENT OUTPUT:

{research}

COMPETITOR AGENT OUTPUT:

{competitor}

EVIDENCE CONFIDENCE:

{confidence}

EVIDENCE ISSUES:

{conflicts}

PREVIOUS MEMORY:

{memory}

Create an executive intelligence report containing:

1. Executive Summary
2. Research Intelligence
3. Emerging Trends
4. Competitor Intelligence
5. Competitive Threats
6. Opportunities
7. Recommended Actions
8. Confidence and Uncertainty

Rules:

- Do not invent facts.
- Use only provided evidence.
- Clearly separate facts from recommendations.
- Clearly mention uncertainty.
- If evidence conflicts, mention the conflict.
"""

    try:

        report = ask_ollama(
            prompt
        )

        return {

            "intelligence_report":
                report
        }

    except Exception as e:

        return {

            "intelligence_report":
                "",

            "errors": [
                f"Intelligence Agent failed: {str(e)}"
            ]
        }


# ============================================================
# SELF EVALUATOR
# ============================================================

def self_evaluate_node(state):

    print(
        "🧪 SELF-EVALUATOR: Checking result..."
    )

    report = state.get(
        "intelligence_report",
        ""
    )

    confidence = state.get(
        "evidence_confidence",
        0
    )

    conflicts = state.get(
        "evidence_conflicts",
        []
    )

    score = 0.0

    if report:

        score += 0.40

    score += (
        confidence
        *
        0.40
    )

    if confidence >= 0.75:

        score += 0.20

    elif confidence >= 0.50:

        score += 0.10

    score -= (
        len(conflicts)
        *
        0.03
    )

    score = max(
        0.0,
        min(
            1.0,
            score
        )
    )

    if confidence < 0.50:

        completed = False

        feedback = (
            "Low evidence confidence. "
            "Autonomous replanning required."
        )

    elif score < 0.70:

        completed = False

        feedback = (
            "Report quality below threshold. "
            "Replanning required."
        )

    else:

        completed = True

        feedback = (
            "Report passed self-evaluation."
        )

    print(
        f"   Evaluation score: {score:.2f}"
    )

    print(
        f"   Decision: {feedback}"
    )

    return {

        "evaluation_score":
            round(
                score,
                2
            ),

        "evaluation_feedback":
            feedback,

        "completed":
            completed
    }


# ============================================================
# REPLANNER
# ============================================================

def replan_node(state):

    iteration = state.get(
        "iteration",
        0
    )

    max_iterations = state.get(
        "max_iterations",
        3
    )

    next_iteration = (
        iteration + 1
    )

    print(
        f"🔄 REPLANNER: "
        f"Iteration {next_iteration}/{max_iterations}"
    )

    if iteration >= max_iterations:

        print(
            "🛑 Maximum iterations reached."
        )

        return {

            "completed":
                False
        }

    print(
        "   Adaptive strategy:"
    )

    print(
        "   → Recollect evidence"
    )

    print(
        "   → Re-evaluate confidence"
    )

    print(
        "   → Regenerate intelligence"
    )

    return {

        "iteration":
            next_iteration,

        "retries":
            state.get(
                "retries",
                0
            ) + 1,

        "completed":
            False
    }


# ============================================================
# ROUTING
# ============================================================

def route_after_research(state):

    papers = state.get(
        "papers",
        []
    )

    errors = state.get(
        "errors",
        []
    )

    research_failed = any(
        "Research tool failed"
        in error
        for error in errors
    )

    if not papers and research_failed:

        return "research_fallback"

    return "research_agent"


def route_after_news(state):

    news = state.get(
        "news",
        []
    )

    errors = state.get(
        "errors",
        []
    )

    news_failed = any(
        "News tool failed"
        in error
        for error in errors
    )

    if not news and news_failed:

        return "news_fallback"

    return "competitor_agent"


def route_after_evaluation(state):

    if state.get(
        "completed",
        False
    ):

        return "end"

    iteration = state.get(
        "iteration",
        0
    )

    max_iterations = state.get(
        "max_iterations",
        3
    )

    if iteration >= max_iterations:

        return "end"

    return "replan"


# ============================================================
# BUILD GRAPH
# ============================================================

def build_agent_graph():

    graph = StateGraph(
        IntelligenceState
    )

    # --------------------------------------------------------
    # NODES
    # --------------------------------------------------------

    graph.add_node(
        "planner",
        planner_node
    )

    graph.add_node(
        "collect_research",
        collect_research_node
    )

    graph.add_node(
        "collect_competitor_news",
        collect_competitor_news_node
    )

    graph.add_node(
        "research_fallback",
        research_fallback_node
    )

    graph.add_node(
        "news_fallback",
        news_fallback_node
    )

    graph.add_node(
        "research_agent",
        research_agent_node
    )

    graph.add_node(
        "competitor_agent",
        competitor_agent_node
    )

    graph.add_node(
        "join_parallel_agents",
        join_parallel_agents_node
    )

    graph.add_node(
        "evidence_judge",
        evidence_judge_node
    )

    graph.add_node(
        "intelligence_agent",
        intelligence_agent_node
    )

    graph.add_node(
        "self_evaluate",
        self_evaluate_node
    )

    graph.add_node(
        "replan",
        replan_node
    )

    # --------------------------------------------------------
    # START
    # --------------------------------------------------------

    graph.add_edge(
        START,
        "planner"
    )

    # --------------------------------------------------------
    # PLANNER → PARALLEL COLLECTION
    # --------------------------------------------------------

    graph.add_edge(
        "planner",
        "collect_research"
    )

    graph.add_edge(
        "planner",
        "collect_competitor_news"
    )

    # --------------------------------------------------------
    # RESEARCH CONDITIONAL ROUTING
    # --------------------------------------------------------

    graph.add_conditional_edges(

        "collect_research",

        route_after_research,

        {

            "research_agent":
                "research_agent",

            "research_fallback":
                "research_fallback"
        }
    )

    # --------------------------------------------------------
    # NEWS CONDITIONAL ROUTING
    # --------------------------------------------------------

    graph.add_conditional_edges(

        "collect_competitor_news",

        route_after_news,

        {

            "competitor_agent":
                "competitor_agent",

            "news_fallback":
                "news_fallback"
        }
    )

    # --------------------------------------------------------
    # FALLBACK → AGENT
    # --------------------------------------------------------

    graph.add_edge(
        "research_fallback",
        "research_agent"
    )

    graph.add_edge(
        "news_fallback",
        "competitor_agent"
    )

    # --------------------------------------------------------
    # PARALLEL AGENTS → JOIN
    #
    # This is VERY IMPORTANT.
    #
    # Both agents must finish before Evidence Judge runs.
    # --------------------------------------------------------

    graph.add_edge(
        "research_agent",
        "join_parallel_agents"
    )

    graph.add_edge(
        "competitor_agent",
        "join_parallel_agents"
    )

    # --------------------------------------------------------
    # JOIN → EVIDENCE JUDGE
    # --------------------------------------------------------

    graph.add_edge(
        "join_parallel_agents",
        "evidence_judge"
    )

    # --------------------------------------------------------
    # EVIDENCE → INTELLIGENCE
    # --------------------------------------------------------

    graph.add_edge(
        "evidence_judge",
        "intelligence_agent"
    )

    # --------------------------------------------------------
    # INTELLIGENCE → EVALUATION
    # --------------------------------------------------------

    graph.add_edge(
        "intelligence_agent",
        "self_evaluate"
    )

    # --------------------------------------------------------
    # EVALUATION → CONDITIONAL ROUTING
    # --------------------------------------------------------

    graph.add_conditional_edges(

        "self_evaluate",

        route_after_evaluation,

        {

            "end":
                END,

            "replan":
                "replan"
        }
    )

    # --------------------------------------------------------
    # REPLAN → PARALLEL COLLECTION
    # --------------------------------------------------------

    graph.add_edge(
        "replan",
        "collect_research"
    )

    graph.add_edge(
        "replan",
        "collect_competitor_news"
    )

    # --------------------------------------------------------
    # CHECKPOINTING
    # --------------------------------------------------------

    checkpointer = MemorySaver()

    return graph.compile(
        checkpointer=checkpointer
    )


# ============================================================
# MAIN TEST
# ============================================================

if __name__ == "__main__":

    print(
        "\n=============================="
    )

    print(
        "LANGGRAPH AUTONOMOUS AGENT TEST"
    )

    print(
        "=============================="
    )

    graph = build_agent_graph()

    initial_state = {

        "topic":
            "Artificial Intelligence",

        "competitors":
            [
                "OpenAI",
                "Google",
                "Anthropic"
            ],

        "iteration":
            0
    }

    config = {

        "configurable":
            {
                "thread_id":
                    "hackathon-test-001"
            }
    }

    try:

        result = graph.invoke(
            initial_state,
            config=config
        )

        save_memory(
            result
        )

        # ----------------------------------------------------
        # RESOURCE CALCULATION
        # ----------------------------------------------------

        total_resources = (

            result.get(
                "research_resource",
                0
            )

            +

            result.get(
                "competitor_resource",
                0
            )
        )

        print(
            "\n=============================="
        )

        print(
            "FINAL RESULT"
        )

        print(
            "=============================="
        )

        print(
            "\nPapers:",
            len(
                result.get(
                    "papers",
                    []
                )
            )
        )

        print(
            "News:",
            len(
                result.get(
                    "news",
                    []
                )
            )
        )

        print(
            "Evidence confidence:",
            result.get(
                "evidence_confidence",
                0
            )
        )

        print(
            "Evaluation score:",
            result.get(
                "evaluation_score",
                0
            )
        )

        print(
            "Iterations:",
            result.get(
                "iteration",
                0
            )
        )

        print(
            "Resources used:",
            total_resources,
            "/",
            result.get(
                "resource_budget",
                20
            )
        )

        print(
            "Completed:",
            result.get(
                "completed",
                False
            )
        )

        print(
            "\nEvaluation:",
            result.get(
                "evaluation_feedback",
                ""
            )
        )

        errors = result.get(
            "errors",
            []
        )

        if errors:

            print(
                "\n⚠️ SYSTEM EVENTS:"
            )

            for error in errors:

                print(
                    " →",
                    error
                )

        conflicts = result.get(
            "evidence_conflicts",
            []
        )

        if conflicts:

            print(
                "\n⚠️ EVIDENCE ISSUES:"
            )

            for conflict in conflicts:

                print(
                    " →",
                    conflict
                )

    except Exception as e:

        print(
            "\n❌ GRAPH EXECUTION FAILED:"
        )

        print(
            str(e)
        )
