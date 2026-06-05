# AI Business Analyst Agent 📊

An AI-powered business analyst agent that acts as a junior business consultant. Built with **LangGraph**, **LangChain**, **Groq**, and **Streamlit**.

## Features

- 🏢 **Company Analysis** — Research business models, products, revenue streams
- 📊 **Market Research** — Industry trends, growth drivers, emerging tech
- 📰 **News Intelligence** — Recent developments with sentiment analysis
- 🏁 **Competitor Analysis** — Competitive landscape and positioning
- 🔄 **SWOT Analysis** — Data-driven strengths, weaknesses, opportunities, threats
- ⚠️ **Risk Assessment** — Business, market, financial, and competitive risks
- 💡 **Strategic Recommendations** — Actionable growth and optimization strategies
- 📝 **Executive Reports** — Professional, downloadable analysis reports

## Architecture

```
START → Planner → Company Research → Market Research → News Research → Competitor Research
    → SWOT Analysis → Risk Assessment → Recommendations → Report Writer → END
```

All nodes are connected via a **LangGraph StateGraph** with a shared `AgentState` (TypedDict).

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Frontend | Streamlit |
| LLM | Groq (llama-3.3-70b-versatile) |
| Agent Framework | LangGraph |
| LLM Framework | LangChain |
| Search | Tavily Search |
| Embeddings | HuggingFace (all-MiniLM-L6-v2) |
| Vector DB | ChromaDB |
| Data Validation | Pydantic |

## Project Structure

```
business_analyst_agent/
├── app.py                    # Streamlit UI
├── graph.py                  # LangGraph workflow
├── state.py                  # Shared state definition
├── agents/                   # Agent node functions
│   ├── planner.py
│   ├── company_research.py
│   ├── market_research.py
│   ├── news_research.py
│   ├── competitor_research.py
│   ├── swot.py
│   ├── risk.py
│   ├── recommendation.py
│   └── report_writer.py
├── tools/                    # Shared tools
│   ├── llm.py               # Groq LLM initialization
│   ├── search_tool.py        # Tavily search functions
│   └── vectorstore.py        # ChromaDB + HuggingFace embeddings
├── prompts/                  # Prompt templates
│   ├── planner_prompt.py
│   ├── swot_prompt.py
│   ├── risk_prompt.py
│   └── report_prompt.py
├── config/
│   └── settings.py           # Environment & configuration
├── data/                     # ChromaDB persistence
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

### 1. Clone the repository

```bash
cd Business_Analyst_Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

**Get your keys:**
- Groq: https://console.groq.com
- Tavily: https://tavily.com

### 5. Run the application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

## Example Queries

- `Analyze Netflix`
- `Analyze Tesla's business model`
- `Compare Netflix vs Disney`
- `Analyze the Indian EV industry`
- `Perform SWOT analysis of OpenAI`

## How It Works

1. **Planner** — Parses your query to identify the company, analysis type, and research objectives
2. **Research Phase** — Four specialized agents gather data via Tavily Search:
   - Company overview, business model, products
   - Market trends, industry growth, opportunities
   - Recent news and sentiment
   - Competitor landscape and positioning
3. **Analysis Phase** — Three agents synthesize the research:
   - SWOT matrix from all data sources
   - Risk assessment across 5 categories
   - Strategic recommendations (immediate → long-term)
4. **Report** — Final agent writes a polished executive report combining everything

All research is also stored in ChromaDB for semantic retrieval, enriching the final report.

## License

MIT
