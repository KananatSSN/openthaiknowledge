"""ข้อ 13 — 9.5 + 5(20 − 18)/10 = 10.5.

``check`` spreads the students over their classes."""
PARAMS = {'f': (18, 10, 7, 5)}
ANSWER = 10.5
VARIANTS = [{'f': (10, 20, 5, 5)}]


def solve(f=(18, 10, 7, 5)):
    return 9.5 + 5 * (sum(f) / 2 - f[0]) / f[1]


def check(f=(18, 10, 7, 5)):
    x = [4.5 + 5 * k + 5 * (j + 1) / n for k, n in enumerate(f) for j in range(n)]
    return x[sum(f) // 2 - 1]
