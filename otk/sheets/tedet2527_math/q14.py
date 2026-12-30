"""ข้อ 14 — 49 − 99.

``check`` adds the numbers; m is the 99."""
PARAMS = {'m': 99}
ANSWER = 50
VARIANTS = [{'m': 79}]


def solve(m=99):
    return (m + 1) // 2


def check(m=99):
    return max(sum((-1) ** k * k for k in range(1, m + 1)), -sum((-1) ** k * k for k in range(1, m + 1)))

