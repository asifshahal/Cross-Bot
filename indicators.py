from datetime import datetime

def find_last_cross(df, short_ma, long_ma):
    df["short"] = df["close"].rolling(short_ma).mean()
    df["long"] = df["close"].rolling(long_ma).mean()

    # Start from the most recent candle and go backwards
    for i in range(len(df) - 1, long_ma, -1):
        prev = df.iloc[i - 1]
        curr = df.iloc[i]

        if prev.short < prev.long and curr.short > curr.long:
            return {
                "type": "GOLDEN",
                "time": datetime.fromtimestamp(curr.time / 1000)
            }

        if prev.short > prev.long and curr.short < curr.long:
            return {
                "type": "DEATH",
                "time": datetime.fromtimestamp(curr.time / 1000)
            }

    return None
