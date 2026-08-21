from typing import TypedDict, Any, List


class FinancialState(TypedDict):

    # User Input

    query: str
    symbol: str

    # Agents

    market: Any
    technical: Any
    news: Any
    risk: Any

    bull: Any
    bear: Any
    judge: Any

    reflection: Any

    report: Any

    investment_score: Any

    # Timeline

    timeline: List[Any]

    # Errors

    errors: List[str]