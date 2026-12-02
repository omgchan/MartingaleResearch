def max_losing_streak(signal):
    streak = 0
    max_streak = 0

    for s in signal:
        if s == -1:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 0

    return max_streak