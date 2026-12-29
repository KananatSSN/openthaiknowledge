"""ข้อ 10 — 524.5 + 10(−30 − 20 + 15 + 20)/100 = 523.

``check`` adds the midpoints."""
PARAMS = {'f': (15, 20, 40, 15, 10)}
ANSWER = 523
VARIANTS = [{'f': (10, 20, 40, 20, 10)}]


def solve(f=(15, 20, 40, 15, 10)):
    return 524.5 + 10 * sum(d * n for d, n in zip((-2, -1, 0, 1, 2), f)) / sum(f)


def check(f=(15, 20, 40, 15, 10)):
    x = [504.5 + 10 * k for k, n in enumerate(f) for _ in range(n)]
    return sum(x) / len(x)
