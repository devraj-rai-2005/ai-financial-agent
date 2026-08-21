from langgraph.graph import StateGraph, END

from backend.agents.technical import technical_agent

from backend.agents.scoring import scoring_agent

from backend.core.state import FinancialState

from backend.agents.supervisor import supervisor_agent
from backend.agents.market import market_agent
from backend.agents.news import news_agent
from backend.agents.risk import risk_agent

from backend.agents.bull import bull_agent
from backend.agents.bear import bear_agent
from backend.agents.judge import judge_agent

from backend.agents.reflection import reflection_agent
from backend.agents.report import report_agent



def build_graph():

    workflow = StateGraph(FinancialState)


    # Add Nodes

    workflow.add_node(
        "supervisor",
        supervisor_agent
    )
    
    
    workflow.add_node(
        "technical",
        technical_agent
    )

    workflow.add_node(
        "market",
        market_agent
    )

    workflow.add_node(
        "news",
        news_agent
    )

    workflow.add_node(
        "risk",
        risk_agent
    )
    
    workflow.add_node(
        "Scoring",
        scoring_agent
    )

    workflow.add_node(
        "bull",
        bull_agent
    )

    workflow.add_node(
        "bear",
        bear_agent
    )

    workflow.add_node(
        "judge",
        judge_agent
    )

    workflow.add_node(
        "reflection",
        reflection_agent
    )

    workflow.add_node(
        "report",
        report_agent
    )


    # Flow

    workflow.set_entry_point(
        "supervisor"
    )
    
    workflow.add_edge("supervisor", "market")
    
    
    workflow.add_edge("market", "technical")
    
    workflow.add_edge("technical", "news")
    
    workflow.add_edge("news", "risk")
    
    workflow.add_edge("risk", "Scoring")
    
    workflow.add_edge("Scoring", "bull")
    
    
    workflow.add_edge("bull", "bear")
    
    workflow.add_edge("bear", "judge")
    
    workflow.add_edge("judge", "reflection")
    
    workflow.add_edge("reflection", "report")
    
    workflow.add_edge("report", END)


    return workflow.compile()



financial_graph = build_graph()



def run_analysis(symbol: str):

    initial_state = {

        "query": symbol,
        "symbol": symbol,

        "market": {},
        "technical": {},
        "news": {},
        "risk": {},

        "bull": {},
        "bear": {},
        "judge": {},

        "reflection": "",
        "report": "",
        "investment_score": {},

        "errors": [],
    }


    result = financial_graph.invoke(
        initial_state
    )


    return result