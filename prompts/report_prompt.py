"""
Prompt template for the Report Writer Agent.
Generates a polished executive business analysis report.
"""

REPORT_PROMPT = """You are a senior business consultant preparing an executive report. Using ALL the research and analysis provided below, create a comprehensive, professional business analysis report for {company}.

== COMPANY RESEARCH ==
{research_data}

== MARKET RESEARCH ==
{market_data}

== NEWS RESEARCH ==
{news_data}

== COMPETITOR RESEARCH ==
{competitor_data}

== SWOT ANALYSIS ==
{swot_analysis}

== RISK ASSESSMENT ==
{risks}

== STRATEGIC RECOMMENDATIONS ==
{recommendations}

== ADDITIONAL CONTEXT ==
{vector_context}

Write a professional executive report with the following structure. Make it detailed, insightful, and actionable.

---

# Executive Summary
Provide a concise 3-4 paragraph summary of the key findings, critical insights, and top-line recommendations.

# Company Overview
Describe the company's business model, products/services, market position, revenue streams, and key metrics. Include recent developments.

# Market Analysis
Analyze industry trends, market size and growth, emerging technologies, and the competitive landscape.

# Competitor Analysis
Compare key competitors, their strengths and weaknesses, market positioning, and competitive dynamics.

# SWOT Analysis
Present the SWOT matrix in a clear, structured format with evidence-based points.

# Risk Assessment
Summarize the key risks by category with likelihood, impact, and mitigation strategies.

# Strategic Recommendations
Present actionable recommendations organized by priority (immediate, short-term, long-term).

# Conclusion
Synthesize the findings and provide a forward-looking outlook.

---

IMPORTANT GUIDELINES:
- Be specific and data-driven, not generic.
- Reference evidence from the research data.
- Use clear headings and subheadings.
- Keep language professional but accessible.
- Include quantitative data where available.
- Make recommendations actionable and prioritized.
"""
