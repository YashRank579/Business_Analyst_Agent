"""
Risk Assessment Agent — Analyzes business, market, financial, and competitive risks.
"""

from state import AgentState
from tools.llm import get_llm
from prompts.risk_prompt import RISK_PROMPT


def risk_node(state: AgentState) -> dict:
    """
    Generate a comprehensive risk assessment based on research and SWOT analysis.
    Runs after the SWOT node so it can incorporate strategic insights.
    """
    llm = get_llm()

    prompt = RISK_PROMPT.format(
        company=state["company"],
        research_data=state.get("research_data", "No company research available."),
        market_data=state.get("market_data", "No market research available."),
        swot_analysis=state.get("swot_analysis", "No SWOT analysis available."),
        news_data=state.get("news_data", "No news data available."),
    )

    response = llm.invoke(prompt)

    return {
        "risks": response.content,
        "status": f"⚠️ Risk assessment complete for {state['company']}",
    }
