"""ข้อ 15 — 30 % are 120, so 5 % are 20.

``check`` finds the whole first; c is the 120."""
PARAMS = {'c': 120}
ANSWER = 20
VARIANTS = [{'c': 180}]


def solve(c=120):
    return c // 6


def check(c=120):
    whole = c * 100 // 30
    return whole * 30 // 100 - whole * 25 // 100
