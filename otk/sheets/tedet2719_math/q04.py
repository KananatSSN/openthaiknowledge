"""ข้อ 4 — 38 − 6.

``check`` adds the monthly rises; h lists the heights."""
PARAMS = {'h': (6, 12, 20, 26, 30, 36, 38)}
ANSWER = 32
VARIANTS = [{'h': (8, 12, 20, 26, 30, 34, 36)}]


def solve(h=(6, 12, 20, 26, 30, 36, 38)):
    return h[-1] - h[0]


def check(h=(6, 12, 20, 26, 30, 36, 38)):
    return sum(b - a for a, b in zip(h, h[1:]))

