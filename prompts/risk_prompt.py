"""
Prompt template for the Risk Assessment Agent.
Analyzes business, market, financial, and competitive risks.
"""

RISK_PROMPT = """You are a senior risk analyst. Based on the research data and SWOT analysis provided, create a comprehensive risk assessment for {company}.

== COMPANY RESEARCH ==
{research_data}

== MARKET RESEARCH ==
{market_data}

== SWOT ANALYSIS ==
{swot_analysis}

== RECENT NEWS ==
{news_data}

Generate a detailed risk assessment with the following categories. For each risk, provide:
- A clear description of the risk
- Likelihood (High / Medium / Low)
- Impact (High / Medium / Low)
- Mitigation suggestions

## 1. Business Risks
Analyze operational risks, execution risks, talent risks, supply chain risks, and technology risks.

## 2. Market Risks
Analyze market volatility, demand shifts, pricing pressures, and market saturation risks.

## 3. Financial Risks
Analyze revenue concentration, cash flow risks, debt levels, currency risks, and funding risks.

## 4. Competitive Risks
Analyze competitor threats, market share erosion, disruption risks, and barriers to entry.

## 5. Regulatory & Compliance Risks
Analyze legal, regulatory, and compliance risks specific to the company's industry and markets.

Be specific and evidence-based. Reference the research data to support your risk assessment.
End with a brief overall risk rating (Low / Moderate / High / Critical) with justification.
"""
