"""
LangGraph State definition for the Business Analyst Agent.
Uses TypedDict to define the shared state that flows through all nodes.
"""

from typing import TypedDict


class AgentState(TypedDict):
    """
    Shared state that is passed between all nodes in the LangGraph workflow.

    Fields:
        query:            Original user query.
        company:          Extracted company name.
        analysis_type:    Type of analysis (full_analysis, swot, etc.).
        industry:         Industry or sector.
        objectives:       Research objectives from the planner.
        research_data:    Company research results (formatted string).
        market_data:      Market/industry research results.
        news_data:        Recent news research results.
        competitor_data:  Competitor analysis results.
        swot_analysis:    Generated SWOT analysis.
        risks:            Risk assessment output.
        recommendations:  Strategic recommendations.
        final_report:     Complete executive report.
        status:           Current workflow status for UI updates.
    """
    query: str
    company: str
    analysis_type: str
    industry: str
    objectives: list[str]
    research_data: str
    market_data: str
    news_data: str
    competitor_data: str
    swot_analysis: str
    risks: str
    recommendations: str
    final_report: str
    status: str
