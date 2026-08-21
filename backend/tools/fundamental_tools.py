import yfinance as yf


def get_fundamentals(symbol: str):

    stock = yf.Ticker(symbol)

    info = stock.info


    return {

        "market_cap":
            info.get("marketCap"),

        "pe_ratio":
            info.get("trailingPE"),

        "eps":
            info.get("trailingEps"),

        "revenue_growth":
            info.get("revenueGrowth"),

        "profit_margin":
            info.get("profitMargins"),

        "debt_to_equity":
            info.get("debtToEquity"),

        "sector":
            info.get("sector")
    }