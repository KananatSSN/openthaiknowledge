"""ข้อ 45 — 13 · 5 · |z|³ = 130|z|, so |z|² = 2.

``check`` halves for the size of z."""
PARAMS = {'k': 130}
ANSWER = 1.4142135623730951
VARIANTS = [{'k': 65}, {'k': 260}]


def solve(k=130):
    return (k / 65) ** 0.5


def check(k=130):
    lo, hi = 1e-6, 50.0
    for _ in range(200):
        r = (lo + hi) / 2
        z = r * complex(0.8, 0.6)
        lo, hi = (r, hi) if abs((5 - 12j) * z ** 3 * (-3 + 4j)) < abs(k * z.conjugate()) else (lo, r)
    return lo
