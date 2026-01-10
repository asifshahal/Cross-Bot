from datetime import datetime

def detect_cross(df, short_ma, long_ma):
    df["short"] = df["close"].rolling(short_ma).mean()
    df["long"] = df["close"].rolling(long_ma).mean()

    if len(df) < long_ma + 2:
        return None

    prev = df.iloc[-2]
    curr = df.iloc[-1]

    if prev.short < prev.long and curr.short > curr.long:
        return "GOLDEN"

    if prev.short > prev.long and curr.short < curr.long:
        return "DEATH"

    return None


def find_last_cross(df, short_ma, long_ma):
    df["short"] = df["close"].rolling(short_ma).mean()
    df["long"] = df["close"].rolling(long_ma).mean()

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
