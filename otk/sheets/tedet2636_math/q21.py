"""ข้อ 21 — 4 · 3/2.

``check`` joins the dots in pairs; n is the 4 dots."""
PARAMS = {'n': 4}
ANSWER = 6
VARIANTS = [{'n': 5}]


def solve(n=4):
    return n * (n - 1) // 2


def check(n=4):
    return len({frozenset((a, b)) for a in range(n) for b in range(n) if a != b})

