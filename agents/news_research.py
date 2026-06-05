"""
News Research Agent — Collects recent news, identifies developments, and extracts sentiment.
"""

from state import AgentState
from tools.llm import get_llm
from tools.search_tool import search_news
from tools.vectorstore import store_research_documents


def news_research_node(state: AgentState) -> dict:
    """
    Search for recent news about the company and synthesize with sentiment analysis.
    """
    company = state["company"]
    llm = get_llm()

    # Step 1: Search for recent news
    search_results = search_news(company)

    if search_results:
        search_context = "\n\n".join(
            f"**{r['title']}** ({r['url']})\n{r['content']}" for r in search_results
        )
    else:
        search_context = "No recent news found."

    # Step 2: Synthesize news with LLM
    synthesis_prompt = f"""You are a business news analyst. Based on the following recent news articles, create a comprehensive news briefing for {company}.

News Articles:
{search_context}

Provide a structured analysis covering:
1. **Key Headlines** - Most important recent news items (with brief summaries)
2. **Major Developments** - Significant business moves, partnerships, product launches, or leadership changes
3. **Financial News** - Any earnings, funding, valuation, or financial updates
4. **Industry Impact** - How recent events affect the company's market position
5. **Sentiment Analysis** - Overall sentiment (Positive / Neutral / Negative) with justification
6. **Outlook** - What the news suggests about the company's near-term trajectory

Be factual and reference specific news items. Clearly distinguish facts from analysis."""

    response = llm.invoke(synthesis_prompt)
    news_output = response.content

    # Step 3: Store in vector DB
    try:
        store_research_documents(
            documents=[news_output],
            metadatas=[{"source": "news_research", "company": company}],
        )
    except Exception as e:
        print(f"[VectorStore Warning] Could not store news research: {e}")

    return {
        "news_data": news_output,
        "status": f"📰 News research complete for {company}",
    }
