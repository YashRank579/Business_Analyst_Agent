"""
Report Writer Agent — Final node that generates a polished executive report.
Combines all research and analysis into a professional document.
"""

from state import AgentState
from tools.llm import get_llm
from tools.vectorstore import retrieve_relevant_context
from prompts.report_prompt import REPORT_PROMPT


def report_writer_node(state: AgentState) -> dict:
    """
    Generate the final executive report using all gathered data.
    Enriches context with semantic retrieval from ChromaDB before generating.
    This is the last node in the workflow.
    """
    company = state["company"]
    llm = get_llm()

    # Retrieve additional context from vector store for richer reports
    try:
        vector_context = retrieve_relevant_context(
            query=f"{company} business analysis overview strategy",
            k=3,
        )
    except Exception:
        vector_context = ""

    # Build the report prompt with all available data
    prompt = REPORT_PROMPT.format(
        company=company,
        research_data=state.get("research_data", "No company research available."),
        market_data=state.get("market_data", "No market research available."),
        news_data=state.get("news_data", "No news data available."),
        competitor_data=state.get("competitor_data", "No competitor data available."),
        swot_analysis=state.get("swot_analysis", "No SWOT analysis available."),
        risks=state.get("risks", "No risk assessment available."),
        recommendations=state.get("recommendations", "No recommendations available."),
        vector_context=vector_context if vector_context else "No additional context.",
    )

    response = llm.invoke(prompt)

    return {
        "final_report": response.content,
        "status": "✅ Executive report generated successfully!",
    }
