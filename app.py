"""
AI Business Analyst Agent — Streamlit Application
Professional UI with sidebar controls, workflow visualization, and tabbed results.
"""

import streamlit as st
import sys
import os
import time

# Ensure the project root is on the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import validate_api_keys


# ── Page Config ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Business Analyst Agent",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS for premium dark theme ────────────────────────────────
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global font */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Main header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.25);
    }
    .main-header h1 {
        color: white;
        font-size: 2.2rem;
        font-weight: 700;
        margin: 0;
    }
    .main-header p {
        color: rgba(255, 255, 255, 0.85);
        font-size: 1.1rem;
        margin-top: 0.5rem;
    }

    /* Status badge */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.35rem 0.9rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 500;
    }
    .status-ok {
        background: rgba(34, 197, 94, 0.15);
        color: #22c55e;
        border: 1px solid rgba(34, 197, 94, 0.3);
    }
    .status-err {
        background: rgba(239, 68, 68, 0.15);
        color: #ef4444;
        border: 1px solid rgba(239, 68, 68, 0.3);
    }

    /* Workflow step card */
    .workflow-step {
        padding: 0.6rem 0.9rem;
        border-radius: 10px;
        margin-bottom: 0.4rem;
        font-size: 0.88rem;
        font-weight: 500;
        background: rgba(255,255,255,0.04);
        border-left: 3px solid #667eea;
    }

    /* Sidebar section titles */
    .sidebar-title {
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #94a3b8;
        margin-top: 1.2rem;
        margin-bottom: 0.5rem;
    }

    /* Tab content area */
    .stTabs [data-baseweb="tab-panel"] {
        padding-top: 1.2rem;
    }

    /* Query input styling */
    .stTextInput > div > div > input {
        border-radius: 12px;
        padding: 0.75rem 1rem;
        font-size: 1rem;
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.7rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        width: 100%;
    }
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }

    /* Uniform styling for the example query buttons */
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="column"]:nth-child(5)) button {
        height: 70px !important;
        padding: 0.5rem 0.5rem !important;
        font-size: 0.85rem !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        text-align: center !important;
    }
    div[data-testid="stHorizontalBlock"]:has(div[data-testid="column"]:nth-child(5)) button p {
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1.2 !important;
    }

    /* Example query chips */
    .example-chip {
        display: inline-block;
        padding: 0.3rem 0.7rem;
        border-radius: 8px;
        background: rgba(102, 126, 234, 0.12);
        color: #667eea;
        font-size: 0.82rem;
        margin: 0.2rem;
        border: 1px solid rgba(102, 126, 234, 0.2);
        cursor: pointer;
    }

    /* Progress indicators */
    .progress-step {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 0;
        font-size: 0.9rem;
    }
    .progress-step .icon {
        font-size: 1.1rem;
    }
</style>
""", unsafe_allow_html=True)


# ── Sidebar ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🤖 Agent Control Panel")

    # API Status
    st.markdown('<div class="sidebar-title">API STATUS</div>', unsafe_allow_html=True)
    api_status = validate_api_keys()
    for key_name, is_set in api_status.items():
        if is_set:
            st.markdown(
                f'<span class="status-badge status-ok">✅ {key_name}</span>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<span class="status-badge status-err">❌ {key_name}</span>',
                unsafe_allow_html=True,
            )

    # Workflow steps
    st.markdown('<div class="sidebar-title">AGENT WORKFLOW</div>', unsafe_allow_html=True)
    workflow_steps = [
        "📋 Planner",
        "🏢 Company Research",
        "📊 Market Research",
        "📰 News Research",
        "🏁 Competitor Research",
        "🔄 SWOT Analysis",
        "⚠️ Risk Assessment",
        "💡 Recommendations",
        "📝 Report Writer",
    ]
    for step in workflow_steps:
        st.markdown(f'<div class="workflow-step">{step}</div>', unsafe_allow_html=True)

    # Settings
    st.markdown('<div class="sidebar-title">SETTINGS</div>', unsafe_allow_html=True)
    st.caption("**Model:** llama-3.3-70b-versatile")
    st.caption("**Temperature:** 0.2")
    st.caption("**Embeddings:** all-MiniLM-L6-v2")
    st.caption("**Search:** Tavily (Advanced)")

    st.markdown("---")
    st.caption("Built with LangGraph · LangChain · Groq")


# ── Main Page ────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>📊 AI Business Analyst Agent</h1>
    <p>Powered by LangGraph &middot; Groq &middot; Tavily Search — Your AI-powered junior business consultant</p>
</div>
""", unsafe_allow_html=True)

# Query input
col_input, col_button = st.columns([4, 1])
with col_input:
    query = st.text_input(
        "Enter your analysis query",
        placeholder="e.g., Analyze Tesla's business model",
        label_visibility="collapsed",
    )
with col_button:
    analyze_button = st.button("🔍 Analyze", use_container_width=True)

# Example queries
st.markdown('**Try these examples:**<div id="example-buttons-marker"></div>', unsafe_allow_html=True)
example_cols = st.columns(5)
examples = [
    "Analyze Netflix",
    "Tesla business model",
    "Compare Netflix vs Disney",
    "Indian EV industry",
    "SWOT analysis of OpenAI",
]
for i, example in enumerate(examples):
    with example_cols[i]:
        if st.button(example, key=f"ex_{i}", use_container_width=True):
            query = example
            analyze_button = True

st.markdown("---")

# ── Run Analysis ─────────────────────────────────────────────────────
if analyze_button and query:
    # Validate API keys before running
    api_status = validate_api_keys()
    missing_keys = [k for k, v in api_status.items() if not v]

    if missing_keys:
        st.error(
            f"⚠️ Missing API keys: {', '.join(missing_keys)}. "
            "Please add them to your `.env` file."
        )
    else:
        # Import the graph only when needed (avoids import errors on missing keys)
        from graph import workflow

        # Initialize state
        initial_state = {
            "query": query,
            "company": "",
            "analysis_type": "",
            "industry": "",
            "objectives": [],
            "research_data": "",
            "market_data": "",
            "news_data": "",
            "competitor_data": "",
            "swot_analysis": "",
            "risks": "",
            "recommendations": "",
            "final_report": "",
            "status": "Starting analysis...",
        }

        # Progress tracking
        progress_container = st.container()
        progress_bar = st.progress(0)
        status_text = st.empty()

        # Node step mapping for progress tracking
        node_steps = {
            "planner": ("📋 Planning analysis...", 10),
            "company_research": ("🏢 Researching company...", 25),
            "market_research": ("📊 Analyzing market trends...", 40),
            "news_research": ("📰 Gathering recent news...", 55),
            "competitor_research": ("🏁 Analyzing competitors...", 70),
            "swot": ("🔄 Generating SWOT analysis...", 78),
            "risk": ("⚠️ Assessing risks...", 85),
            "recommendation": ("💡 Generating recommendations...", 92),
            "report_writer": ("📝 Writing executive report...", 98),
        }

        # Stream the graph execution to show real-time progress
        final_state = None
        try:
            for event in workflow.stream(initial_state):
                # Each event is a dict {node_name: state_update}
                for node_name, state_update in event.items():
                    if node_name in node_steps:
                        label, pct = node_steps[node_name]
                        status_text.markdown(f"**{label}**")
                        progress_bar.progress(pct)
                    # Merge updates into final state
                    if final_state is None:
                        final_state = {**initial_state, **state_update}
                    else:
                        final_state.update(state_update)

            progress_bar.progress(100)
            status_text.markdown("**✅ Analysis complete!**")
            time.sleep(0.5)
            progress_bar.empty()
            status_text.empty()

        except Exception as e:
            st.error(f"❌ Analysis failed: {str(e)}")
            st.stop()

        if final_state:
            # ── Results Tabs ─────────────────────────────────────────
            st.markdown(
                f"### 📊 Analysis Results: **{final_state.get('company', query)}**"
            )

            tab_research, tab_swot, tab_risks, tab_recs, tab_report = st.tabs(
                ["🔬 Research", "🔄 SWOT", "⚠️ Risks", "💡 Recommendations", "📝 Full Report"]
            )

            with tab_research:
                st.markdown("#### 🏢 Company Research")
                st.markdown(final_state.get("research_data", "_No data available._"))

                st.markdown("---")

                st.markdown("#### 📊 Market Research")
                st.markdown(final_state.get("market_data", "_No data available._"))

                st.markdown("---")

                st.markdown("#### 📰 Recent News")
                st.markdown(final_state.get("news_data", "_No data available._"))

                st.markdown("---")

                st.markdown("#### 🏁 Competitor Analysis")
                st.markdown(final_state.get("competitor_data", "_No data available._"))

            with tab_swot:
                st.markdown("#### 🔄 SWOT Analysis")
                st.markdown(final_state.get("swot_analysis", "_No data available._"))

            with tab_risks:
                st.markdown("#### ⚠️ Risk Assessment")
                st.markdown(final_state.get("risks", "_No data available._"))

            with tab_recs:
                st.markdown("#### 💡 Strategic Recommendations")
                st.markdown(
                    final_state.get("recommendations", "_No data available._")
                )

            with tab_report:
                st.markdown("#### 📝 Executive Report")
                st.markdown(final_state.get("final_report", "_No data available._"))

                # Download button for the report
                if final_state.get("final_report"):
                    st.download_button(
                        label="📥 Download Report",
                        data=final_state["final_report"],
                        file_name=f"{final_state.get('company', 'analysis')}_report.md",
                        mime="text/markdown",
                    )

elif analyze_button and not query:
    st.warning("Please enter a company or industry to analyze.")
