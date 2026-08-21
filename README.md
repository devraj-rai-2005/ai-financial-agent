# 🚀 Multi-Agent Financial Intelligence Platform

> An autonomous AI-powered financial research system that analyzes stocks using specialized AI agents, real-time market data, technical indicators, financial news, risk analysis, adversarial investment debate, reflection, and final report generation.

---

## 🧠 Overview

The **Multi-Agent Financial Intelligence Platform** is an AI engineering project designed to simulate a professional financial research team.

Instead of relying on a single LLM to analyze a stock, the platform uses multiple specialized AI agents coordinated through **LangGraph**. Each agent performs a specific research task and contributes its findings to a shared financial analysis workflow.

The system ultimately produces a structured investment research report containing:

- 📊 **Market Analysis**
- 📈 **Technical Analysis**
- 📰 **News & Sentiment Analysis**
- 🛡️ **Risk Analysis**
- 🐂 **Bull Thesis**
- 🐻 **Bear Thesis**
- ⚖️ **Investment Judge**
- 🧠 **Reflection & Quality Control**
- ⭐ **Investment Score**
- 📄 **Final Investment Report**
- 🤖 **Agent Execution Timeline**

---

## 🏗️ System Architecture

```text
                         ┌──────────────────┐
                         │   User / Stock   │
                         │      Symbol      │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   Supervisor     │
                         │      Agent       │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   Market Agent   │
                         │ Price / Volume   │
                         │  Fundamentals    │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │ Technical Agent  │
                         │ RSI / MACD / MA  │
                         │ Bollinger Bands  │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │    News Agent    │
                         │ News + Sentiment │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │    Risk Agent    │
                         │ Risk Assessment  │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   Bull Agent 🐂  │
                         │  Bullish Thesis  │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   Bear Agent 🐻  │
                         │  Bearish Thesis  │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   Judge Agent ⚖️ │
                         │ Final Evaluation │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │ Reflection Agent │
                         │ Quality Control  │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  Report Agent 📄 │
                         │ Final Research   │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  Streamlit UI 📊 │
                         └──────────────────┘
```

---

## 🤖 AI Agent Team

### 1. Supervisor Agent
Controls the overall research workflow and initializes the analysis process.
- **Responsibilities:**
  - Receive stock symbol
  - Initialize financial state
  - Coordinate downstream agents
  - Manage workflow execution

### 2. Market Agent 📊
Acts as the fundamental market-data analyst.
- **Analyzes:**
  - Current & historical price action
  - Trading volume & volatility
  - 52-week high / low metrics
  - Market capitalization & P/E ratio
  - Beta & overall market trends

### 3. Technical Agent 📈
Acts as a quantitative technical analyst.
- **Indicators:**
  - RSI (Relative Strength Index)
  - MACD (Moving Average Convergence Divergence)
  - SMA / EMA Moving Averages
  - Bollinger Bands & trend direction
- *Example Output:*
  - `RSI: 63.82` | `MACD: Bullish` | `Trend: Strong Bullish` | `Bollinger Bands: Inside Bands`

### 4. News Agent 📰
Retrieves recent financial news and evaluates market impact.
- **Responsibilities:**
  - Fetch recent market news via financial news APIs
  - Identify major events & catalyst drivers
  - Analyze market sentiment
  - Generate forward-looking news outlook

### 5. Risk Agent 🛡️
Evaluates comprehensive multi-dimensional investment risks.
- **Considers:**
  - Volatility & technical drawdown risks
  - Valuation compression risks
  - Macro-economic uncertainty & news fallout
  - Produces structured risk assessment and risk score

---

## ⚔️ AI Investment Committee & Adversarial Debate

Instead of asking a single LLM *"Should I buy this stock?"*, the system runs an adversarial debate loop:

```text
              Financial Data
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
     🐂 Bull Agent       🐻 Bear Agent
          │                   │
          └─────────┬─────────┘
                    ▼
              ⚖️ Judge Agent
                    │
                    ▼
              🧠 Reflection
                    │
                    ▼
              📄 Final Report
```

- **🐂 Bull Agent:** Builds the strongest possible bullish investment thesis (growth catalysts, momentum, valuation upside).
- **🐻 Bear Agent:** Challenges assumptions with stress tests, downside scenarios, macroeconomic headwinds, and overextension risks.
- **⚖️ Judge Agent:** Evaluates arguments objectively against underlying fundamentals, indicators, and sentiment to issue a balanced verdict.
- **🧠 Reflection Agent:** Serves as the quality-control reviewer to catch hallucinations, unsupported claims, or cognitive biases before finalizing.

---

## ⭐ Investment Scoring & Execution Timeline

### Investment Score
Combines research dimensions into a unified score (0–100):

```text
Investment Score: 83 / 100
[████████████████░░░░]
Verdict: BUY / OVERWEIGHT
```

### 🤖 Agent Execution Timeline
Provides real-time observability into the agentic workflow:

- `Supervisor Agent` — `✓ Completed (0.42s)`
- `Market Agent` — `✓ Completed (1.18s)`
- `Technical Agent` — `✓ Completed (0.95s)`
- `News Agent` — `✓ Completed (2.10s)`
- `Risk Agent` — `✓ Completed (1.45s)`
- `Bull Agent` — `✓ Completed (1.80s)`
- `Bear Agent` — `✓ Completed (1.75s)`
- `Judge Agent` — `✓ Completed (1.60s)`
- `Reflection Agent` — `✓ Completed (1.20s)`
- `Report Agent` — `✓ Completed (2.30s)`

---

## 🛠️ Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **Python 3.11** | Core platform language |
| **LangGraph** | Multi-agent state orchestration & graph execution |
| **LangChain** | LLM orchestration and prompt engineering |
| **FastAPI** | High-performance backend API layer |
| **Streamlit** | Interactive UI and analytical dashboard |
| **Plotly** | Dynamic financial charts (Candlesticks, Indicators, Gauges) |
| **Pandas / NumPy** | Financial time-series processing |
| **yFinance / Market APIs** | Real-time & historical financial market data |
| **NewsAPI** | Real-time financial news stream |

---

## 📁 Project Structure

```text
PROJECT 04 MULTI AGENT FINANCIAL ANALYSIS/
│
├── backend/
│   ├── agents/
│   │   ├── supervisor.py
│   │   ├── market.py
│   │   ├── technical.py
│   │   ├── news.py
│   │   ├── risk.py
│   │   ├── bull.py
│   │   ├── bear.py
│   │   ├── judge.py
│   │   ├── reflection.py
│   │   ├── scoring.py
│   │   └── report.py
│   │
│   ├── tools/
│   │   ├── stock_tools.py
│   │   ├── technical_tools.py
│   │   └── news_tools.py
│   │
│   ├── core/
│   │   ├── graph.py
│   │   └── state.py
│   │
│   ├── utils/
│   │   ├── llm.py
│   │   └── timeline.py
│   │
│   ├── api/
│   │   └── routes.py
│   │
│   └── main.py
│
├── frontend/
│   └── streamlit_app.py
│
├── .env
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/multi-agent-financial-analysis.git
cd multi-agent-financial-analysis
```

### 2. Create a Virtual / Conda Environment
```bash
conda create -n financial-ai python=3.11 -y
conda activate financial-ai
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
NEWS_API_KEY=your_news_api_key_here
```

---

## ▶️ Running the Application

### Option A: Standard Execution

1. **Start the FastAPI Backend:**
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
   *Backend running at:* `http://127.0.0.1:8000`

2. **Start the Streamlit Frontend (in a new terminal):**
   ```bash
   streamlit run frontend/streamlit_app.py
   ```
   *Dashboard opens in your browser at:* `http://localhost:8501`

### Option B: Docker Compose
```bash
docker-compose up --build
```

---

## 🧠 Engineering Concepts Demonstrated

- **Multi-Agent Systems:** Distributed specialization with dedicated agent domains.
- **LangGraph State Management:** Global immutable state propagation across synchronous and asynchronous nodes.
- **Adversarial Reasoning:** Bull vs. Bear debate prevents confirmation bias.
- **Reflective AI Layer:** Self-correction and verification before final research delivery.
- **Observability:** Granular agent timeline metrics and status reporting.

---

## 🏆 Key Features

| Feature | Status |
| :--- | :---: |
| Multi-Agent Architecture | ✅ |
| LangGraph State Graph Workflow | ✅ |
| Market & Fundamental Analysis | ✅ |
| Technical Quantitative Indicators (RSI, MACD, BB) | ✅ |
| Real-time News & Sentiment Scoring | ✅ |
| Adversarial Bull / Bear Debate Committee | ✅ |
| Judge & Reflection Quality Control | ✅ |
| Weighted Investment Scoring | ✅ |
| Comprehensive Final Report Synthesis | ✅ |
| Agent Execution Timeline & Latency Metrics | ✅ |
| FastAPI REST API Layer | ✅ |
| Interactive Streamlit Dashboard with Plotly | ✅ |
| Docker & Containerization Support | ✅ |

---

## ⚠️ Disclaimer

> This project is built for **educational and AI engineering demonstration purposes only**. The generated analysis is not financial advice and should not be used as the sole basis for investment decisions. Always perform independent due diligence.

---

## 👨‍💻 Author

**DEV**  
*AI Engineer | Multi-Agent Systems | LLMs | LangGraph | LangChain | n8n*
