"""
LangGraph Workflow — Wires all agent nodes into a StateGraph.
Implements the full business analysis pipeline:
  Planner → [Company, Market, News, Competitor] → SWOT → Risk → Recommendation → Report
"""

from langgraph.graph import StateGraph, START, END
from state import AgentState

# Import all agent nodes
from agents.planner import planner_node
from agents.company_research import company_research_node
from agents.market_research import market_research_node
from agents.news_research import news_research_node
from agents.competitor_research import competitor_research_node
from agents.swot import swot_node
from agents.risk import risk_node
from agents.recommendation import recommendation_node
from agents.report_writer import report_writer_node


def build_graph() -> StateGraph:
    """
    Build and compile the LangGraph workflow.

    Graph structure:
        START
          → planner
          → company_research → market_research → news_research → competitor_research
          → swot
          → risk
          → recommendation
          → report_writer
          → END

    Note: The four research nodes run sequentially in this implementation
    to avoid Groq rate-limit issues. Each node is independent and only
    reads `company`/`industry` from state, so ordering doesn't matter.
    If you have higher rate limits, you can restructure for parallel execution.
    """
    # Create the graph with our state schema
    graph = StateGraph(AgentState)

    # ── Add Nodes ────────────────────────────────────────────────────
    graph.add_node("planner", planner_node)
    graph.add_node("company_research", company_research_node)
    graph.add_node("market_research", market_research_node)
    graph.add_node("news_research", news_research_node)
    graph.add_node("competitor_research", competitor_research_node)
    graph.add_node("swot", swot_node)
    graph.add_node("risk", risk_node)
    graph.add_node("recommendation", recommendation_node)
    graph.add_node("report_writer", report_writer_node)

    # ── Add Edges ────────────────────────────────────────────────────
    # START → Planner
    graph.add_edge(START, "planner")

    # Planner → Research (sequential to respect rate limits)
    graph.add_edge("planner", "company_research")
    graph.add_edge("company_research", "market_research")
    graph.add_edge("market_research", "news_research")
    graph.add_edge("news_research", "competitor_research")

    # Research → Analysis pipeline
    graph.add_edge("competitor_research", "swot")
    graph.add_edge("swot", "risk")
    graph.add_edge("risk", "recommendation")
    graph.add_edge("recommendation", "report_writer")

    # Report Writer → END
    graph.add_edge("report_writer", END)

    return graph.compile()


# Pre-compiled graph instance for import
workflow = build_graph()
