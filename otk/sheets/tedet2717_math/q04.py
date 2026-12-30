"""ข้อ 4 — (8 + 12) ÷ 2 × 6.

``check`` adds a rectangle and a triangle; t is the upper side."""
PARAMS = {'t': 8}
ANSWER = 60
VARIANTS = [{'t': 6}]


def solve(t=8):
    return (t + 12) * (10 - 4) // 2


def check(t=8):
    h = 10 - 4
    return t * h + (12 - t) * h // 2

