"""
Market Research Agent — Researches industry trends, growth drivers, and opportunities.
"""

from state import AgentState
from tools.llm import get_llm
from tools.search_tool import search_market
from tools.vectorstore import store_research_documents


def market_research_node(state: AgentState) -> dict:
    """
    Research market and industry trends using Tavily search + LLM synthesis.
    """
    company = state["company"]
    industry = state.get("industry", "General")
    llm = get_llm()

    # Step 1: Search for market data
    search_results = search_market(company)

    if search_results:
        search_context = "\n\n".join(
            f"**{r['title']}**\n{r['content']}" for r in search_results
        )
    else:
        search_context = "No search results available."

    # Step 2: Synthesize market research with LLM
    synthesis_prompt = f"""You are a market research analyst. Based on the following search results, create a comprehensive market analysis for the industry that {company} operates in ({industry}).

Search Results:
{search_context}

Provide a detailed analysis covering:
1. **Industry Overview** - Current state of the industry
2. **Market Size & Growth** - TAM, growth rates, projections
3. **Key Trends** - Major trends shaping the industry
4. **Growth Drivers** - What's fueling growth
5. **Emerging Technologies** - Tech innovations impacting the sector
6. **Market Opportunities** - Untapped or growing opportunities
7. **Challenges** - Key headwinds and barriers

Be specific, include numbers where available, and reference the search data."""

    response = llm.invoke(synthesis_prompt)
    market_output = response.content

    # Step 3: Store in vector DB
    try:
        store_research_documents(
            documents=[market_output],
            metadatas=[{"source": "market_research", "company": company}],
        )
    except Exception as e:
        print(f"[VectorStore Warning] Could not store market research: {e}")

    return {
        "market_data": market_output,
        "status": f"📊 Market research complete for {industry}",
    }
