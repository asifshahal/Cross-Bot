from datetime import datetime

def find_last_cross(df, ma_period=200):
    df["ma200"] = df["close"].rolling(ma_period).mean()
    df = df.dropna(subset=["ma200"])

    if len(df) < 2:
        return None

    # Walk backwards to find last breakout
    for i in range(len(df) - 1, 0, -1):
        prev = df.iloc[i - 1]
        curr = df.iloc[i]

        # Golden Cross: price breaks ABOVE MA200
        if prev.close < prev.ma200 and curr.close > curr.ma200:
            return {
                "type": "GOLDEN",
                "time": datetime.fromtimestamp(curr.time / 1000)
            }

        # Death Cross: price breaks BELOW MA200
        if prev.close > prev.ma200 and curr.close < curr.ma200:
            return {
                "type": "DEATH",
                "time": datetime.fromtimestamp(curr.time / 1000)
            }

    return None
