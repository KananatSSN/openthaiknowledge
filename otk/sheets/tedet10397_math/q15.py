"""ข้อ 15 — 25 pupils.

``check`` counts pairs; n is the number of pencils of Tony."""
PARAMS = {'n': 24}
ANSWER = 600
VARIANTS = [{'n': 20}]


def solve(n=24):
    return (n + 1) * n


def check(n=24):
    return sum(a != b for a in range(n + 1) for b in range(n + 1))

