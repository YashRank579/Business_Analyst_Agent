"""
Company Research Agent — Researches company overview, business model, and products.
Uses Tavily search + LLM synthesis.
"""

from state import AgentState
from tools.llm import get_llm
from tools.search_tool import search_company
from tools.vectorstore import store_research_documents


def company_research_node(state: AgentState) -> dict:
    """
    Research the company using Tavily search, then synthesize findings with the LLM.
    Stores results in ChromaDB for later retrieval.
    """
    company = state["company"]
    llm = get_llm()

    # Step 1: Search for company information
    search_results = search_company(company)

    # Build context from search results
    if search_results:
        search_context = "\n\n".join(
            f"**{r['title']}**\n{r['content']}" for r in search_results
        )
    else:
        search_context = "No search results available."

    # Step 2: Synthesize research with LLM
    synthesis_prompt = f"""You are a business research analyst. Based on the following search results, create a comprehensive company research report for {company}.

Search Results:
{search_context}

Provide a detailed analysis covering:
1. **Company Overview** - What the company does, its mission, and history
2. **Business Model** - How the company makes money
3. **Products & Services** - Key offerings
4. **Revenue Streams** - Primary revenue sources and financial highlights
5. **Market Position** - Where the company stands in its industry
6. **Key Metrics** - Important numbers, growth rates, user base, etc.

Be specific and data-driven. Use the search results as evidence."""

    response = llm.invoke(synthesis_prompt)
    research_output = response.content

    # Step 3: Store in vector DB for later retrieval
    try:
        store_research_documents(
            documents=[research_output],
            metadatas=[{"source": "company_research", "company": company}],
        )
    except Exception as e:
        print(f"[VectorStore Warning] Could not store company research: {e}")

    return {
        "research_data": research_output,
        "status": f"🏢 Company research complete for {company}",
    }
