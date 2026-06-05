"""
SWOT Analysis Agent — Generates a professional SWOT matrix from all research data.
"""

from state import AgentState
from tools.llm import get_llm
from prompts.swot_prompt import SWOT_PROMPT


def swot_node(state: AgentState) -> dict:
    """
    Generate a comprehensive SWOT analysis using all gathered research data.
    This node runs after all four research nodes have completed.
    """
    llm = get_llm()

    # Format the prompt with all available research data
    prompt = SWOT_PROMPT.format(
        company=state["company"],
        research_data=state.get("research_data", "No company research available."),
        market_data=state.get("market_data", "No market research available."),
        competitor_data=state.get("competitor_data", "No competitor data available."),
        news_data=state.get("news_data", "No news data available."),
    )

    response = llm.invoke(prompt)

    return {
        "swot_analysis": response.content,
        "status": f"🔄 SWOT analysis complete for {state['company']}",
    }
