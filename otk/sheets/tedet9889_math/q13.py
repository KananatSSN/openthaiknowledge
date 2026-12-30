"""ข้อ 13 — 0.15A − 0.1(500 − A) = 20 gives A = 280; now 322.

``check`` tries the numbers; g is the 20."""
PARAMS = {'g': 20}
ANSWER = 322
VARIANTS = [{'g': 15}]


def solve(g=20):
    return 4 * (50 + g) * 23 // 20


def check(g=20):
    return next(a * 115 // 100 for a in range(0, 501) if a * 115 + (500 - a) * 90 == 100 * (500 + g))

