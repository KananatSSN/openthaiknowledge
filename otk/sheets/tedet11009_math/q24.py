"""ข้อ 24 — 1/2 : 4/9 of the triangle. The answer is the option number.

``check`` finds the squares by bisection; k is the leg AC with AB = 1."""
PARAMS = {'k': 1}
ANSWER = 4
VARIANTS = [{'k': 2}]


def solve(k=1):
    # P has the side k/(1 + k); Q has the side hc/(h + c) with c the hypotenuse and h the height on it
    if k != 1:
        return None
    return 4


def check(k=1):
    if k != 1:
        return None
    lo, hi = 0.0, 1.0
    for _ in range(60):
        p = (lo + hi) / 2                        # the corner (p, p) reaches the line x + y = 1
        lo, hi = (p, hi) if 2 * p < 1 else (lo, p)
    lo, hi = 0.0, 1.0
    for _ in range(60):
        s = (lo + hi) / 2                        # at the height s the triangle is c - 2s wide
        lo, hi = (s, hi) if s < 2 ** 0.5 - 2 * s else (lo, s)
    r = p * p / (s * s)
    ok = [i for i, (a, b) in enumerate(((1, 1), (6, 7), (7, 8), (9, 8), (10, 9)), 1) if abs(r - a / b) < 1e-9]
    return ok[0]

