"""ข้อ 26 — 1/m − 1/6 = 1/n − 1/m gives n = 6m/(12 − m), largest for m = 11: 66.

``check`` tries all numbers; k is the 6."""
PARAMS = {'k': 6}
ANSWER = 66
VARIANTS = [{'k': 4}]


def solve(k=6):
    return max(k * m // (2 * k - m) for m in range(1, 2 * k) if k * m % (2 * k - m) == 0)


def check(k=6):
    best = 0
    for m in range(1, 2 * k + 5):
        for n in range(1, 1000):
            if 2 * k * n == m * n + k * m:
                best = max(best, n)
    return best

