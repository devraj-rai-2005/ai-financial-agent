import pandas as pd


def calculate_technical_indicators(data: dict) -> dict:
    """
    Calculate technical indicators from stock history.
    """

    close = pd.Series(data["history"])

    # ==========================
    # SMA
    # ==========================
    sma20 = close.rolling(20).mean()
    sma50 = close.rolling(50).mean()

    # ==========================
    # EMA
    # ==========================
    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()

    # ==========================
    # MACD
    # ==========================
    macd = ema12 - ema26
    signal = macd.ewm(span=9, adjust=False).mean()

    if macd.iloc[-1] > signal.iloc[-1]:
        macd_signal = "Bullish"
    else:
        macd_signal = "Bearish"

    # ==========================
    # RSI
    # ==========================
    delta = close.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    latest_rsi = float(rsi.iloc[-1])

    if latest_rsi > 70:
        rsi_state = "Overbought"

    elif latest_rsi < 30:
        rsi_state = "Oversold"

    else:
        rsi_state = "Neutral"

    # ==========================
    # Bollinger Bands
    # ==========================
    std = close.rolling(20).std()

    upper = sma20 + (2 * std)
    lower = sma20 - (2 * std)

    current = close.iloc[-1]

    if current > upper.iloc[-1]:
        bb_signal = "Above Upper Band"

    elif current < lower.iloc[-1]:
        bb_signal = "Below Lower Band"

    else:
        bb_signal = "Inside Bands"

    # ==========================
    # Trend
    # ==========================
    if current > sma20.iloc[-1] > sma50.iloc[-1]:
        trend = "Strong Bullish"

    elif current > sma50.iloc[-1]:
        trend = "Bullish"

    elif current < sma20.iloc[-1] < sma50.iloc[-1]:
        trend = "Strong Bearish"

    else:
        trend = "Neutral"

    return {

        "rsi": round(latest_rsi, 2),

        "rsi_signal": rsi_state,

        "macd": round(float(macd.iloc[-1]), 3),

        "signal": round(float(signal.iloc[-1]), 3),

        "macd_signal": macd_signal,

        "ema12": round(float(ema12.iloc[-1]), 2),

        "ema26": round(float(ema26.iloc[-1]), 2),

        "sma20": round(float(sma20.iloc[-1]), 2),

        "sma50": round(float(sma50.iloc[-1]), 2),

        "bollinger_upper": round(float(upper.iloc[-1]), 2),

        "bollinger_lower": round(float(lower.iloc[-1]), 2),

        "bollinger_signal": bb_signal,

        "trend": trend,
    }