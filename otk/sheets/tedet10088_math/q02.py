"""ข้อ 2 — 25 + 29 + 33 + 37.

``check`` adds the squares with their signs; n is the last number."""
PARAMS = {'n': 19}
ANSWER = 124
VARIANTS = [{'n': 21}]


def solve(n=19):
    return sum(range(12, n + 1))


def check(n=19):
    return sum((-1) ** (k + 1) * k * k for k in range(12, n + 1))

