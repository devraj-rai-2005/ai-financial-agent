import yfinance as yf
import pandas as pd


def get_price_history(symbol: str):
    stock = yf.Ticker(symbol)
    df = stock.history(period="6mo")

    if df.empty:
        return None

    return df[["Close"]]


def get_returns(symbol: str):
    df = get_price_history(symbol)

    if df is None:
        return None

    df["returns"] = df["Close"].pct_change()
    return df