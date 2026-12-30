"""ข้อ 7 — 600 · 24 + 500 · 33.5 = 31150 g = 31.15 kg.

``check`` adds the boxes and bottles in kg; n is the 600."""
PARAMS = {'n': 600}
ANSWER = 31.15
TOL = 1e-09
VARIANTS = [{'n': 800}]


def solve(n=600):
    return (24 * n + 16750) / 1000


def check(n=600):
    return round(sum(0.024 for _ in range(n)) + sum(0.0335 for _ in range(500)), 6)

