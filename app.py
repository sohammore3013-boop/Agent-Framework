import streamlit as st
from dotenv import load_dotenv

from multi_agent import run_multi_agent_system
from ai_agent import ask_agent
from analyzer import calculate_basic_trends

from memory import (
    initialize_memory,
    save_scan,
    get_previous_scans,
    save_conversation,
    get_conversation_history,
)

# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()
initialize_memory()

st.set_page_config(
    page_title="IntelliQ",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
<style>

/* =========================
   GLOBAL
   ========================= */

.stApp {
    background:
        radial-gradient(
            circle at 80% 0%,
            rgba(99,102,241,0.10),
            transparent 30%
        ),
        #070A11;

    color: #E5E7EB;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.8rem;
    padding-bottom: 4rem;
}


/* =========================
   SIDEBAR
   ========================= */

section[data-testid="stSidebar"] {
    background: #0A0E17;
    border-right: 1px solid #1D2636;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem;
}

.sidebar-brand {
    font-size: 28px;
    font-weight: 900;
    color: #F8FAFC;
    letter-spacing: -1px;
}

.sidebar-brand span {
    color: #818CF8;
}

.sidebar-tagline {
    color: #64748B;
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 1.4px;
    margin-top: 2px;
    margin-bottom: 25px;
}

.sidebar-heading {
    color: #475569;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-top: 18px;
    margin-bottom: 8px;
}


/* =========================
   PAGE HEADER
   ========================= */

.page-title {
    font-size: 40px;
    font-weight: 900;
    color: #F8FAFC;
    letter-spacing: -2px;
    line-height: 1.1;
}

.page-subtitle {
    color: #64748B;
    font-size: 14px;
    margin-top: 7px;
    margin-bottom: 22px;
}


/* =========================
   SYSTEM BADGE
   ========================= */

.system-badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;

    padding: 8px 13px;

    background: rgba(16,185,129,0.08);
    border: 1px solid rgba(16,185,129,0.25);

    border-radius: 999px;

    color: #34D399;

    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.system-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #34D399;
    box-shadow: 0 0 10px rgba(52,211,153,0.8);
}


/* =========================
   HERO CARD
   ========================= */

.hero-card {
    position: relative;

    background:
        radial-gradient(
            circle at 90% 20%,
            rgba(99,102,241,0.22),
            transparent 30%
        ),
        linear-gradient(
            135deg,
            #11172A,
            #0B101C
        );

    border: 1px solid #293455;

    border-radius: 18px;

    padding: 25px;

    margin-bottom: 22px;

    overflow: hidden;
}

.hero-label {
    color: #818CF8;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.hero-title {
    color: #F8FAFC;
    font-size: 24px;
    font-weight: 850;
    margin-top: 7px;
}

.hero-description {
    color: #94A3B8;
    font-size: 13px;
    line-height: 1.6;
    max-width: 800px;
    margin-top: 7px;
}


/* =========================
   METRIC CARDS
   ========================= */

.metric-card {
    background: linear-gradient(
        145deg,
        #111827,
        #0C111B
    );

    border: 1px solid #1F2A3D;

    border-radius: 15px;

    padding: 18px;

    min-height: 125px;

    transition: all 0.2s ease;
}

.metric-card:hover {
    border-color: #3B4A70;
    transform: translateY(-2px);
}

.metric-icon {
    font-size: 20px;
}

.metric-label {
    color: #64748B;
    font-size: 10px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 8px;
}

.metric-value {
    color: #F8FAFC;
    font-size: 31px;
    font-weight: 900;
    margin-top: 2px;
}


/* =========================
   SECTION
   ========================= */

.section-title {
    color: #F8FAFC;
    font-size: 20px;
    font-weight: 850;
    margin-top: 30px;
    margin-bottom: 13px;
}


/* =========================
   INTELLIGENCE CARD
   ========================= */

.intelligence-card {
    background:
        linear-gradient(
            135deg,
            rgba(79,70,229,0.18),
            rgba(15,23,42,0.95)
        );

    border: 1px solid #343A70;

    border-left: 4px solid #6366F1;

    border-radius: 15px;

    padding: 23px;

    margin-bottom: 20px;

    line-height: 1.7;
}


/* =========================
   TARGET CARD
   ========================= */

.target-card {
    background: #0E1521;

    border: 1px solid #1E293B;

    border-radius: 13px;

    padding: 15px 18px;

    margin-bottom: 20px;
}

.target-label {
    color: #64748B;
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 1.4px;
}

.target-value {
    color: #E2E8F0;
    font-size: 13px;
    font-weight: 650;
    margin-top: 5px;
}


/* =========================
   AGENT PIPELINE
   ========================= */

.pipeline {
    background: #0C121D;
    border: 1px solid #1E293B;
    border-radius: 15px;
    padding: 20px;
}

.pipeline-step {
    display: flex;
    align-items: center;
    gap: 13px;

    background: #111927;

    border: 1px solid #202D42;

    border-radius: 11px;

    padding: 12px 14px;

    margin-bottom: 9px;
}

.pipeline-icon {
    width: 34px;
    height: 34px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 9px;

    background: #1A2140;

    font-size: 17px;
}

.pipeline-name {
    color: #E2E8F0;
    font-size: 12px;
    font-weight: 750;
}

.pipeline-status {
    color: #4ADE80;
    font-size: 9px;
    font-weight: 800;
    margin-left: auto;
}


/* =========================
   AGENT CARDS
   ========================= */

.agent-card {
    background: linear-gradient(
        145deg,
        #111927,
        #0C121D
    );

    border: 1px solid #202D42;

    border-radius: 15px;

    padding: 20px;

    min-height: 165px;

    margin-bottom: 14px;
}

.agent-icon {
    font-size: 25px;
}

.agent-name {
    color: #F8FAFC;
    font-size: 16px;
    font-weight: 800;
    margin-top: 9px;
}

.agent-description {
    color: #64748B;
    font-size: 12px;
    line-height: 1.6;
    margin-top: 6px;
}

.agent-status {
    display: inline-block;

    margin-top: 12px;

    padding: 4px 9px;

    border-radius: 999px;

    background: rgba(34,197,94,0.08);

    border: 1px solid rgba(34,197,94,0.2);

    color: #4ADE80;

    font-size: 9px;
    font-weight: 800;
}


/* =========================
   ACTIVITY
   ========================= */

.activity-item {
    background: #0F1723;

    border: 1px solid #1E293B;

    border-radius: 10px;

    padding: 11px 14px;

    margin-bottom: 7px;

    color: #CBD5E1;

    font-size: 12px;
}


/* =========================
   MEMORY CARDS
   ========================= */

.memory-card {
    background: #101722;

    border: 1px solid #1E293B;

    border-radius: 13px;

    padding: 18px;
}

.memory-value {
    color: #F8FAFC;
    font-size: 27px;
    font-weight: 900;
}

.memory-label {
    color: #64748B;
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 4px;
}


/* =========================
   INPUTS
   ========================= */

.stTextInput input,
.stTextArea textarea {
    background: #0D1420 !important;
    color: #E2E8F0 !important;

    border: 1px solid #263244 !important;

    border-radius: 9px !important;
}


/* =========================
   BUTTONS
   ========================= */

.stButton > button {
    min-height: 42px;

    border-radius: 10px;

    border: 1px solid #303D57;

    background: #141D2D;

    color: #E2E8F0;

    font-weight: 750;

    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #6366F1;
    background: #1A2340;
    color: white;
}


/* =========================
   EXPANDERS
   ========================= */

[data-testid="stExpander"] {
    background: #0E1520;
    border: 1px solid #1E293B;
    border-radius: 11px;
}


/* =========================
   TABS
   ========================= */

button[data-baseweb="tab"] {
    color: #64748B;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #818CF8;
}


/* =========================
   FOOTER
   ========================= */

.footer {
    text-align: center;
    color: #475569;
    font-size: 10px;
    margin-top: 45px;
    padding-top: 20px;
    border-top: 1px solid #182233;
}

</style>
""",
    unsafe_allow_html=True,
)

# ============================================================
# SESSION STATE
# ============================================================

defaults = {
    "papers": [],
    "news": [],
    "report": "",
    "trends": {},
    "scan_completed": False,
    "agent_activity": [],
    "agent_decision": {},
    "conversation_history": [],
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">
            ⚡ Intelli<span>Q</span>
        </div>

        <div class="sidebar-tagline">
            Intelligence Command Platform
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-heading">NAVIGATION</div>',
        unsafe_allow_html=True,
    )

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "🔬 Research",
            "🏢 Competitors",
            "📈 Trends",
            "🤖 Agents",
            "🧠 Memory",
            "💬 AI Agent",
        ],
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown(
        '<div class="sidebar-heading">MONITORING TARGET</div>',
        unsafe_allow_html=True,
    )

    topic = st.text_input(
        "Research Topic",
        value="Artificial Intelligence",
    )

    competitor_text = st.text_area(
        "Competitors",
        value="OpenAI, Google, Anthropic",
        height=90,
    )

    competitors = [
        company.strip()
        for company in competitor_text.split(",")
        if company.strip()
    ]

    st.markdown("")

    scan_button = st.button(
        "⚡ RUN INTELLIGENCE SCAN",
        use_container_width=True,
        type="primary",
    )

    st.divider()

    st.markdown(
        """
        <div class="system-badge">
            <span class="system-dot"></span>
            SYSTEM ONLINE
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# INTELLIGENCE SCAN
# ============================================================

if scan_button:

    with st.spinner(
        "🤖 Autonomous intelligence system processing..."
    ):

        try:

            result = run_multi_agent_system(
                topic,
                competitors,
            )

            st.session_state.papers = result.get(
                "research",
                {},
            ).get(
                "papers",
                [],
            )

            st.session_state.news = result.get(
                "competitor",
                {},
            ).get(
                "news",
                [],
            )

            st.session_state.trends = (
                calculate_basic_trends(
                    st.session_state.papers,
                    st.session_state.news,
                )
            )

            st.session_state.report = result.get(
                "report",
                "",
            )

            st.session_state.agent_activity = result.get(
                "activity",
                [],
            )

            st.session_state.agent_decision = result.get(
                "decision",
                {},
            )

            save_scan(
                topic=topic,
                competitors=competitors,
                summary=st.session_state.report,
                threats="See intelligence report",
                opportunities="See intelligence report",
                recommendations="See intelligence report",
            )

            st.session_state.scan_completed = True

            st.success(
                "✅ Intelligence scan completed successfully."
            )

        except Exception as e:

            st.error(
                f"❌ Scan failed: {e}"
            )


# ============================================================
# DASHBOARD
# ============================================================

if page == "🏠 Dashboard":

    header_left, header_right = st.columns(
        [4, 1]
    )

    with header_left:

        st.markdown(
            '<div class="page-title">Intelligence Command Center</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="page-subtitle">'
            'Autonomous research monitoring, competitor intelligence '
            'and strategic signal detection.'
            '</div>',
            unsafe_allow_html=True,
        )

    with header_right:

        st.markdown(
            """
            <div style="text-align:right;">
                <div class="system-badge">
                    <span class="system-dot"></span>
                    LIVE SYSTEM
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # --------------------------------------------------------
    # TARGET
    # --------------------------------------------------------

    st.markdown(
        f"""
        <div class="target-card">

            <div class="target-label">
                CURRENT INTELLIGENCE TARGET
            </div>

            <div class="target-value">
                🎯 {topic}
                &nbsp;&nbsp; • &nbsp;&nbsp;
                🏢 {", ".join(competitors)}
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # METRICS
    # --------------------------------------------------------

    active_signals = len(
        [
            x
            for x in st.session_state.trends.values()
            if x > 0
        ]
    )

    metrics = [
        (
            "🔬",
            "Research Papers",
            len(st.session_state.papers),
        ),
        (
            "📰",
            "News Signals",
            len(st.session_state.news),
        ),
        (
            "📈",
            "Active Signals",
            active_signals,
        ),
        (
            "🏢",
            "Competitors",
            len(competitors),
        ),
    ]

    cols = st.columns(4)

    for col, metric in zip(cols, metrics):

        with col:

            icon, label, value = metric

            st.markdown(
                f"""
                <div class="metric-card">

                    <div class="metric-icon">
                        {icon}
                    </div>

                    <div class="metric-label">
                        {label}
                    </div>

                    <div class="metric-value">
                        {value}
                    </div>

                </div>
                """,
                unsafe_allow_html=True,
            )

    # --------------------------------------------------------
    # EXECUTIVE INTELLIGENCE
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-title">🔥 Executive Intelligence</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.report:

        st.markdown(
            '<div class="intelligence-card">',
            unsafe_allow_html=True,
        )

        st.markdown(
            st.session_state.report
        )

        st.markdown(
            '</div>',
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            """
            <div class="hero-card">

                <div class="hero-label">
                    READY FOR INTELLIGENCE SCAN
                </div>

                <div class="hero-title">
                    Turn scattered information into strategy.
                </div>

                <div class="hero-description">
                    Configure a research topic and competitors
                    from the sidebar, then launch the autonomous
                    intelligence scan.
                </div>

            </div>
            """,
            unsafe_allow_html=True,
        )

    # --------------------------------------------------------
    # LOWER DASHBOARD
    # --------------------------------------------------------

    left, right = st.columns(
        [1.35, 1]
    )

    # --------------------------------------------------------
    # SIGNALS
    # --------------------------------------------------------

    with left:

        st.markdown(
            '<div class="section-title">📈 Emerging Signals</div>',
            unsafe_allow_html=True,
        )

        trend_data = {
            keyword: count
            for keyword, count
            in st.session_state.trends.items()
            if count > 0
        }

        if trend_data:

            st.bar_chart(
                trend_data,
                height=310,
            )

        else:

            st.info(
                "Run a scan to detect emerging signals."
            )

    # --------------------------------------------------------
    # PIPELINE
    # --------------------------------------------------------

    with right:

        st.markdown(
            '<div class="section-title">🤖 Agent Pipeline</div>',
            unsafe_allow_html=True,
        )

        pipeline_agents = [
            ("🧠", "Planner", "READY"),
            ("🔬", "Research Agent", "READY"),
            ("🏢", "Competitor Agent", "READY"),
            ("🔎", "Evidence Judge", "READY"),
            ("🧠", "Intelligence Agent", "READY"),
            ("🧪", "Self-Evaluator", "READY"),
        ]

        html = '<div class="pipeline">'

        for icon, name, status in pipeline_agents:

            html += f"""
            <div class="pipeline-step">

                <div class="pipeline-icon">
                    {icon}
                </div>

                <div class="pipeline-name">
                    {name}
                </div>

                <div class="pipeline-status">
                    ● {status}
                </div>

            </div>
            """

        html += "</div>"

        st.markdown(
            html,
            unsafe_allow_html=True,
        )


# ============================================================
# RESEARCH
# ============================================================

elif page == "🔬 Research":

    st.markdown(
        '<div class="page-title">Research Intelligence</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Scientific publications collected by the intelligence engine.'
        '</div>',
        unsafe_allow_html=True,
    )

    if not st.session_state.papers:

        st.info(
            "No research papers available. Run an intelligence scan first."
        )

    else:

        for index, paper in enumerate(
            st.session_state.papers,
            start=1,
        ):

            title = paper.get(
                "title",
                "Unknown Research Paper",
            )

            with st.expander(
                f"🔬 {index:02d}  {title}"
            ):

                st.markdown(
                    f"**Authors:** "
                    f"{', '.join(paper.get('authors', []))}"
                )

                st.markdown(
                    f"**Published:** "
                    f"`{paper.get('published', '')}`"
                )

                st.markdown(
                    f"**Abstract**"
                )

                st.write(
                    paper.get(
                        "summary",
                        "No summary available.",
                    )
                )

                if paper.get("url"):

                    st.link_button(
                        "Read Research Paper →",
                        paper["url"],
                    )


# ============================================================
# COMPETITORS
# ============================================================

elif page == "🏢 Competitors":

    st.markdown(
        '<div class="page-title">Competitor Intelligence</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Monitor competitor activity, market movements and industry news.'
        '</div>',
        unsafe_allow_html=True,
    )

    competitor_columns = st.columns(
        min(len(competitors), 3)
        if competitors
        else 1
    )

    for index, company in enumerate(competitors):

        with competitor_columns[
            index % len(competitor_columns)
        ]:

            st.markdown(
                f"""
                <div class="agent-card">

                    <div class="agent-icon">
                        🏢
                    </div>

                    <div class="agent-name">
                        {company}
                    </div>

                    <div class="agent-description">
                        Monitoring technology,
                        research, products and
                        market activity.
                    </div>

                    <span class="agent-status">
                        ● MONITORING
                    </span>

                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        '<div class="section-title">📰 Industry Activity</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.news:

        for article in st.session_state.news:

            with st.expander(
                f"🌐 {article.get('title', 'News Article')}"
            ):

                st.markdown(
                    f"**Source:** "
                    f"{article.get('source', 'Unknown')}"
                )

                st.markdown(
                    f"**Published:** "
                    f"`{article.get('published', '')}`"
                )

                st.write(
                    article.get(
                        "description",
                        "No description available.",
                    )
                )

                if article.get("url"):

                    st.link_button(
                        "Read Full Story →",
                        article["url"],
                    )

    else:

        st.info(
            "No competitor news available yet."
        )


# ============================================================
# TRENDS
# ============================================================

elif page == "📈 Trends":

    st.markdown(
        '<div class="page-title">Trend Intelligence</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Identify recurring topics and emerging signals across collected intelligence.'
        '</div>',
        unsafe_allow_html=True,
    )

    trend_data = {
        keyword: count
        for keyword, count
        in st.session_state.trends.items()
        if count > 0
    }

    if trend_data:

        st.markdown(
            '<div class="section-title">📊 Signal Frequency</div>',
            unsafe_allow_html=True,
        )

        st.bar_chart(
            trend_data,
            height=450,
        )

        st.markdown(
            '<div class="section-title">🔥 Detected Signals</div>',
            unsafe_allow_html=True,
        )

        trend_columns = st.columns(2)

        for index, (keyword, count) in enumerate(
            trend_data.items()
        ):

            with trend_columns[
                index % 2
            ]:

                st.markdown(
                    f"""
                    <div class="memory-card">

                        <div class="memory-value">
                            {count}
                        </div>

                        <div class="memory-label">
                            {keyword.upper()} SIGNALS
                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    else:

        st.info(
            "Run an intelligence scan to detect trends."
        )


# ============================================================
# AGENTS
# ============================================================

elif page == "🤖 Agents":

    st.markdown(
        '<div class="page-title">Multi-Agent Command Center</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Specialized AI agents collaborate to transform raw information into strategic intelligence.'
        '</div>',
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # ARCHITECTURE
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="hero-card">

            <div class="hero-label">
                MULTI-AGENT ARCHITECTURE
            </div>

            <div class="hero-title">
                Planner → Parallel Agents → Judge → Intelligence → Evaluation
            </div>

            <div class="hero-description">
                The system separates research discovery,
                competitor monitoring, evidence evaluation
                and intelligence synthesis into specialized
                agent responsibilities.
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # AGENT CARDS
    # --------------------------------------------------------

    agent_data = [
        (
            "🧠",
            "Planner Agent",
            "Creates the intelligence plan and determines the next actions.",
        ),
        (
            "🔬",
            "Research Agent",
            "Analyzes scientific publications and identifies technical developments.",
        ),
        (
            "🏢",
            "Competitor Agent",
            "Analyzes competitor activity, market signals and industry news.",
        ),
        (
            "🔎",
            "Evidence Judge",
            "Evaluates evidence quality and calculates confidence.",
        ),
        (
            "🧠",
            "Intelligence Agent",
            "Combines agent outputs into an executive intelligence report.",
        ),
        (
            "🧪",
            "Self-Evaluator",
            "Checks report quality and determines whether further work is required.",
        ),
    ]

    for row in range(0, len(agent_data), 2):

        cols = st.columns(2)

        for col, agent in zip(
            cols,
            agent_data[row:row + 2],
        ):

            icon, name, description = agent

            with col:

                st.markdown(
                    f"""
                    <div class="agent-card">

                        <div class="agent-icon">
                            {icon}
                        </div>

                        <div class="agent-name">
                            {name}
                        </div>

                        <div class="agent-description">
                            {description}
                        </div>

                        <span class="agent-status">
                            ● READY
                        </span>

                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    # --------------------------------------------------------
    # DECISION
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-title">🧠 Latest Planner Decision</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.agent_decision:

        decision = st.session_state.agent_decision

        c1, c2 = st.columns(2)

        with c1:

            if decision.get(
                "use_research",
                True,
            ):

                st.success(
                    "🔬 Research Agent activated"
                )

            else:

                st.info(
                    "🔬 Research Agent skipped"
                )

        with c2:

            if decision.get(
                "use_competitor",
                True,
            ):

                st.success(
                    "🏢 Competitor Agent activated"
                )

            else:

                st.info(
                    "🏢 Competitor Agent skipped"
                )

        st.info(
            decision.get(
                "reason",
                "No planner reasoning available.",
            )
        )

    else:

        st.info(
            "Run an intelligence scan to see the planner decision."
        )

    # --------------------------------------------------------
    # ACTIVITY
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-title">⚡ Agent Activity</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.agent_activity:

        for activity in st.session_state.agent_activity:

            st.markdown(
                f"""
                <div class="activity-item">
                    ✓ {activity}
                </div>
                """,
                unsafe_allow_html=True,
            )

    else:

        st.info(
            "No agent activity yet."
        )


# ============================================================
# MEMORY
# ============================================================

elif page == "🧠 Memory":

    st.markdown(
        '<div class="page-title">Memory Center</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Persistent intelligence scans and conversation context.'
        '</div>',
        unsafe_allow_html=True,
    )

    previous_scans = get_previous_scans(
        limit=100
    )

    conversations = get_conversation_history(
        limit=100
    )

    # --------------------------------------------------------
    # MEMORY METRICS
    # --------------------------------------------------------

    memory_metrics = [
        (
            len(previous_scans),
            "Stored Scans",
        ),
        (
            len(conversations),
            "Conversations",
        ),
        (
            len(st.session_state.papers),
            "Current Papers",
        ),
    ]

    cols = st.columns(3)

    for col, metric in zip(
        cols,
        memory_metrics,
    ):

        with col:

            value, label = metric

            st.markdown(
                f"""
                <div class="memory-card">

                    <div class="memory-value">
                        {value}
                    </div>

                    <div class="memory-label">
                        {label}
                    </div>

                </div>
                """,
                unsafe_allow_html=True,
            )

    # --------------------------------------------------------
    # SCANS
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-title">🗂️ Previous Intelligence Scans</div>',
        unsafe_allow_html=True,
    )

    if previous_scans:

        for scan in previous_scans:

            (
                scan_id,
                timestamp,
                old_topic,
                old_competitors,
                summary,
                threats,
                opportunities,
                recommendations,
            ) = scan

            with st.expander(
                f"📊 {old_topic} • {timestamp}"
            ):

                st.markdown(
                    f"**Competitors:** {old_competitors}"
                )

                st.markdown(
                    "### Intelligence Report"
                )

                st.write(
                    summary
                )

    else:

        st.info(
            "No previous scans stored."
        )

    # --------------------------------------------------------
    # CONVERSATIONS
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-title">💬 Conversation Memory</div>',
        unsafe_allow_html=True,
    )

    if conversations:

        for (
            timestamp,
            old_question,
            old_answer,
        ) in conversations:

            with st.expander(
                f"💬 {old_question}"
            ):

                st.caption(
                    timestamp
                )

                st.markdown(
                    "**USER**"
                )

                st.write(
                    old_question
                )

                st.markdown(
                    "**AGENT**"
                )

                st.write(
                    old_answer
                )

    else:

        st.info(
            "No conversation history yet."
        )

# ============================================================
# AI AGENT
# ============================================================

elif page == "💬 AI Agent":

    st.markdown(
        '<div class="page-title">AI Intelligence Agent</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Ask strategic questions using collected intelligence and conversation memory.'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="hero-card">

            <div class="hero-label">
                STRATEGIC INTELLIGENCE ASSISTANT
            </div>

            <div class="hero-title">
                Ask questions. Explore the intelligence.
            </div>

            <div class="hero-description">
                The assistant uses the latest research,
                competitor news and previous conversations
                as context for its answers.
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )

    question = st.text_input(
        "Strategic question",
        placeholder=(
            "What are our competitors focusing on?"
        ),
    )

    if st.button(
        "🤖 ASK INTELLIGENCE AGENT",
        type="primary",
    ):

        if not question:

            st.warning(
                "Please enter a question first."
            )

        else:

            context = ""

            # ------------------------------------------------
            # CONVERSATION MEMORY
            # ------------------------------------------------

            previous_conversations = (
                get_conversation_history(
                    limit=5
                )
            )

            for (
                timestamp,
                old_question,
                old_answer,
            ) in previous_conversations:

                context += f"""
Previous Conversation:

User:
{old_question}

Agent:
{old_answer}

-------------------------
"""

            # ------------------------------------------------
            # RESEARCH
            # ------------------------------------------------

            for paper in st.session_state.papers:

                context += f"""
Research Paper:
{paper.get('title', '')}

Summary:
{paper.get('summary', '')}

-------------------------
"""

            # ------------------------------------------------
            # NEWS
            # ------------------------------------------------

            for article in st.session_state.news:

                context += f"""
News Article:
{article.get('title', '')}

Description:
{article.get('description', '')}

-------------------------
"""

            with st.spinner(
                "🧠 Analyzing intelligence context..."
            ):

                answer = ask_agent(
                    question,
                    context,
                )

            save_conversation(
                question,
                answer,
            )

            st.session_state.conversation_history.append(
                {
                    "question": question,
                    "answer": answer,
                }
            )

            st.markdown(
                '<div class="section-title">💡 Intelligence Response</div>',
                unsafe_allow_html=True,
            )

            st.markdown(
                f"""
                <div class="intelligence-card">
                    {answer}
                </div>
                """,
                unsafe_allow_html=True,
            )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">

        ⚡ IntelliQ
        &nbsp;•&nbsp;
        Autonomous Research Intelligence
        &nbsp;•&nbsp;
        Multi-Agent AI Engine

    </div>
    """,
    unsafe_allow_html=True,
)
