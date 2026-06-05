"""
Tavily Search wrapper functions for the Business Analyst Agent.
Each function performs a domain-specific search and returns clean structured data.
"""

from tavily import TavilyClient
from config.settings import TAVILY_API_KEY, TAVILY_MAX_RESULTS


def _get_client() -> TavilyClient:
    """Create Tavily client. Raises if API key is missing."""
    if not TAVILY_API_KEY:
        raise ValueError(
            "TAVILY_API_KEY is not set. "
            "Please add it to your .env file (see .env.example)."
        )
    return TavilyClient(api_key=TAVILY_API_KEY)


def _run_search(query: str, max_results: int = TAVILY_MAX_RESULTS) -> list[dict]:
    """
    Execute a Tavily search and return a list of result dicts.
    Each result contains: title, url, content.
    Returns an empty list on failure so the pipeline can continue gracefully.
    """
    try:
        client = _get_client()
        response = client.search(
            query=query,
            max_results=max_results,
            search_depth="advanced",
        )
        # Extract relevant fields from each result
        results = []
        for item in response.get("results", []):
            results.append({
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "content": item.get("content", ""),
            })
        return results
    except Exception as e:
        print(f"[Search Error] {e}")
        return []


# ── Domain-Specific Search Functions ──────────────────────────────────


def search_company(company: str) -> list[dict]:
    """Search for company overview, business model, products, and revenue streams."""
    query = (
        f"{company} company overview business model products services "
        f"revenue streams key metrics 2025 2026"
    )
    return _run_search(query)


def search_market(company: str) -> list[dict]:
    """Search for industry trends, market size, growth drivers, and opportunities."""
    query = (
        f"{company} industry market trends market size growth drivers "
        f"emerging technologies opportunities 2025 2026"
    )
    return _run_search(query)


def search_news(company: str) -> list[dict]:
    """Search for recent news, major developments, and announcements."""
    query = f"{company} latest news recent developments announcements 2026"
    return _run_search(query)


def search_competitors(company: str) -> list[dict]:
    """Search for competitors, competitive landscape, and market positioning."""
    query = (
        f"{company} top competitors competitive analysis market share "
        f"comparison strengths weaknesses"
    )
    return _run_search(query)
