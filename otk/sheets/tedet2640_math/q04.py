"""ข้อ 4 — 14 · 30.

``check`` adds home by home; n is the 30 homes."""
PARAMS = {'n': 30}
ANSWER = 420
VARIANTS = [{'n': 25}]


def solve(n=30):
    return 14 * n


def check(n=30):
    return sum(14 for _ in range(n))

