from fastapi import APIRouter
from backend.core.graph import run_analysis

router = APIRouter()


@router.get("/analyze/{symbol}")
def analyze(symbol: str):

    result = run_analysis(symbol)

    return {
        "symbol": symbol,
        "result": result
    }