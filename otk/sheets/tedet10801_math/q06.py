"""ข้อ 6 — 54 + 39.

``check`` counts the small parts; b is the end of the lower strip in millimetres."""
PARAMS = {'b': 69}
ANSWER = 93
VARIANTS = [{'b': 72}]


def solve(b=69):
    return 54 + b - 30


def check(b=69):
    return sum((k < 54) + (30 <= k < b) for k in range(100))

