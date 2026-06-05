"""
Planner Agent — First node in the workflow.
Parses the user query and extracts structured analysis parameters.
"""

import json
from state import AgentState
from tools.llm import get_llm
from prompts.planner_prompt import PLANNER_PROMPT


def planner_node(state: AgentState) -> dict:
    """
    Analyze the user query and extract:
    - Company name
    - Analysis type
    - Industry
    - Research objectives

    Returns a partial state update with the extracted fields.
    """
    llm = get_llm()
    query = state["query"]

    # Ask the LLM to parse the query into structured JSON
    prompt = PLANNER_PROMPT.format(query=query)
    response = llm.invoke(prompt)
    response_text = response.content.strip()

    # Parse the JSON response from the LLM
    try:
        # Handle cases where LLM wraps JSON in markdown code blocks
        if response_text.startswith("```"):
            response_text = response_text.split("```")[1]
            if response_text.startswith("json"):
                response_text = response_text[4:]
            response_text = response_text.strip()

        plan = json.loads(response_text)
    except json.JSONDecodeError:
        # Fallback: use the query as the company name with full analysis
        plan = {
            "company": query.replace("Analyze", "").replace("analyze", "").strip(),
            "analysis_type": "full_analysis",
            "industry": "General",
            "objectives": [
                "Research company overview and business model",
                "Analyze market position and industry trends",
                "Identify competitors and competitive advantages",
                "Assess risks and opportunities",
            ],
        }

    return {
        "company": plan.get("company", query),
        "analysis_type": plan.get("analysis_type", "full_analysis"),
        "industry": plan.get("industry", "General"),
        "objectives": plan.get("objectives", []),
        "status": f"📋 Planning complete — analyzing {plan.get('company', query)}",
    }
