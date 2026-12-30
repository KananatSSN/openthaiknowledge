"""ข้อ 3 — 32 ÷ 4.

``check`` tries the sides; w is the wire of 32 cm."""
PARAMS = {'w': 32}
ANSWER = 8
VARIANTS = [{'w': 44}]


def solve(w=32):
    return w // 4


def check(w=32):
    return next(s for s in range(1, 100) if 4 * s == w)

