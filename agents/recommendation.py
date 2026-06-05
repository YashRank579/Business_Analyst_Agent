"""
Recommendation Agent — Generates strategic recommendations based on all analysis.
"""

from state import AgentState
from tools.llm import get_llm


def recommendation_node(state: AgentState) -> dict:
    """
    Generate actionable strategic recommendations based on research, SWOT, and risk data.
    Runs after Risk Assessment so it can factor in identified risks.
    """
    llm = get_llm()

    prompt = f"""You are a senior strategy consultant. Based on the comprehensive analysis below, generate detailed strategic recommendations for {state['company']}.

== COMPANY RESEARCH ==
{state.get('research_data', 'N/A')}

== MARKET RESEARCH ==
{state.get('market_data', 'N/A')}

== SWOT ANALYSIS ==
{state.get('swot_analysis', 'N/A')}

== RISK ASSESSMENT ==
{state.get('risks', 'N/A')}

Generate strategic recommendations in the following structure:

## Immediate Actions (0-3 months)
Provide 3-4 specific, actionable recommendations for immediate implementation.
For each recommendation, include:
- What to do
- Why it matters
- Expected impact

## Short-Term Strategy (3-12 months)
Provide 3-4 recommendations for the next year.
For each recommendation, include:
- Strategic initiative description
- Resources needed
- Key milestones

## Long-Term Strategy (1-3 years)
Provide 3-4 recommendations for long-term growth.
For each recommendation, include:
- Vision and strategic direction
- Competitive positioning impact
- Investment requirements

## Growth Opportunities
Identify 3-5 specific growth opportunities with market potential.

## Cost Optimization
Suggest 2-3 areas where the company can optimize costs without hurting growth.

## Innovation Priorities
Recommend 2-3 innovation or R&D focus areas.

Make recommendations specific, actionable, and backed by the analysis data. Avoid generic advice."""

    response = llm.invoke(prompt)

    return {
        "recommendations": response.content,
        "status": f"💡 Recommendations generated for {state['company']}",
    }
