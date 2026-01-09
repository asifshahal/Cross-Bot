import pandas_ta as ta

def detect_cross(df, short_ma=50, long_ma=200):
    df["short"] = ta.sma(df["close"], length=short_ma)
    df["long"] = ta.sma(df["close"], length=long_ma)

    prev = df.iloc[-2]
    curr = df.iloc[-1]

    if prev.short < prev.long and curr.short > curr.long:
        return "GOLDEN"
    elif prev.short > prev.long and curr.short < curr.long:
        return "DEATH"
    return None
