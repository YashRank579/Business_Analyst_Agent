"""
Competitor Research Agent — Identifies competitors and compares positioning.
"""

from state import AgentState
from tools.llm import get_llm
from tools.search_tool import search_competitors
from tools.vectorstore import store_research_documents


def competitor_research_node(state: AgentState) -> dict:
    """
    Research competitors using Tavily search and synthesize competitive analysis.
    """
    company = state["company"]
    llm = get_llm()

    # Step 1: Search for competitor data
    search_results = search_competitors(company)

    if search_results:
        search_context = "\n\n".join(
            f"**{r['title']}**\n{r['content']}" for r in search_results
        )
    else:
        search_context = "No competitor data found."

    # Step 2: Synthesize competitor analysis with LLM
    synthesis_prompt = f"""You are a competitive intelligence analyst. Based on the following search results, create a comprehensive competitor analysis for {company}.

Search Results:
{search_context}

Provide a detailed analysis covering:
1. **Key Competitors** - Identify the top 3-5 direct competitors
2. **Competitive Landscape** - Overview of the competitive environment
3. **Competitor Profiles** - For each major competitor:
   - Business model and key offerings
   - Market share and positioning
   - Key strengths
   - Key weaknesses
4. **Competitive Advantages of {company}** - What sets {company} apart
5. **Competitive Threats** - Where competitors are gaining ground
6. **Market Share Distribution** - Relative positions of key players

Be specific and evidence-based. Include quantitative data where available."""

    response = llm.invoke(synthesis_prompt)
    competitor_output = response.content

    # Step 3: Store in vector DB
    try:
        store_research_documents(
            documents=[competitor_output],
            metadatas=[{"source": "competitor_research", "company": company}],
        )
    except Exception as e:
        print(f"[VectorStore Warning] Could not store competitor research: {e}")

    return {
        "competitor_data": competitor_output,
        "status": f"🏁 Competitor research complete for {company}",
    }
