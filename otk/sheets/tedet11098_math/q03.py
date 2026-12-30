"""ข้อ 3 — 5 − a = 3 and −2a = b/2.

``check`` tests many x for all a and b; k is the coefficient 3."""
PARAMS = {'k': 3}
ANSWER = 10
VARIANTS = [{'k': 2}]


def solve(k=3):
    a = 5 - k
    return a + 4 * a


def check(k=3):
    out = [a - b for a in range(-9, 10) for b in range(-40, 41) if all(2 * (5 * x - a * (x + 2)) == b + 2 * k * x for x in range(-5, 6))]
    return out[0] if len(out) == 1 else None

