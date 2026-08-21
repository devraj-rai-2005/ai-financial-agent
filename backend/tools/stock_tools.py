from __future__ import annotations

import numpy as np
import yfinance as yf


def get_stock_data(symbol: str) -> dict:
    """
    Fetch rich stock market data for downstream AI agents.

    Supports:
    - US Stocks (AAPL, MSFT, NVDA, etc.)
    - Indian NSE Stocks (ONGC, TCS, RELIANCE, INFY, etc.)
      without requiring the user to type ".NS".
    """

    symbol = symbol.upper().strip()

    # ----------------------------
    # Try original symbol first
    # ----------------------------
    ticker = yf.Ticker(symbol)
    hist = ticker.history(period="1y")

    # ----------------------------
    # If not found, try NSE (.NS)
    # ----------------------------
    if hist.empty and "." not in symbol:
        nse_symbol = symbol + ".NS"

        ticker = yf.Ticker(nse_symbol)
        hist = ticker.history(period="1y")

        if not hist.empty:
            symbol = nse_symbol

    # ----------------------------
    # If still not found
    # ----------------------------
    if hist.empty:
        raise ValueError(f"No market data found for {symbol}")

    hist = hist.dropna()

    close = hist["Close"]
    volume = hist["Volume"]

    ma20 = close.rolling(20).mean()
    ma50 = close.rolling(50).mean()

    daily_returns = close.pct_change().dropna()

    volatility = float(
        daily_returns.std() * np.sqrt(252) * 100
    )

    # ----------------------------
    # Safe info fetch
    # ----------------------------
    try:
        info = ticker.info
    except Exception:
        info = {}

    return {
        "symbol": symbol,

        "current_price": round(float(close.iloc[-1]), 2),

        "previous_close": round(float(close.iloc[-2]), 2),

        "price_change": round(
            float(close.iloc[-1] - close.iloc[-2]),
            2,
        ),

        "price_change_percent": round(
            float(
                (close.iloc[-1] - close.iloc[-2])
                / close.iloc[-2]
                * 100
            ),
            2,
        ),

        "history": [
            round(float(x), 2)
            for x in close.tolist()
        ],

        "volume": [
            int(v)
            for v in volume.tolist()
        ],

        "dates": [
            str(d.date())
            for d in hist.index
        ],

        "ma20": (
            round(float(ma20.iloc[-1]), 2)
            if not np.isnan(ma20.iloc[-1])
            else None
        ),

        "ma50": (
            round(float(ma50.iloc[-1]), 2)
            if not np.isnan(ma50.iloc[-1])
            else None
        ),

        "high52": round(float(close.max()), 2),

        "low52": round(float(close.min()), 2),

        "open": round(float(hist["Open"].iloc[-1]), 2),

        "high": round(float(hist["High"].iloc[-1]), 2),

        "low": round(float(hist["Low"].iloc[-1]), 2),

        "market_cap": info.get("marketCap"),

        "enterprise_value": info.get("enterpriseValue"),

        "pe_ratio": info.get("trailingPE"),

        "forward_pe": info.get("forwardPE"),

        "peg_ratio": info.get("pegRatio"),

        "beta": info.get("beta"),

        "eps": info.get("trailingEps"),

        "dividend_yield": info.get("dividendYield"),

        "fifty_day_average": info.get("fiftyDayAverage"),

        "two_hundred_day_average": info.get(
            "twoHundredDayAverage"
        ),

        "average_volume": info.get("averageVolume"),

        "sector": info.get("sector"),

        "industry": info.get("industry"),

        "country": info.get("country"),

        "currency": info.get("currency"),

        "exchange": info.get("exchange"),

        "website": info.get("website"),

        "employees": info.get("fullTimeEmployees"),

        "volatility": round(volatility, 2),
    }