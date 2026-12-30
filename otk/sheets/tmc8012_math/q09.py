"""ข้อ 9 — 3p = 7q gives (p, q) = (7k, 3k), so |z|² ≥ 58 · 58 = 3364.

``check`` searches whole numbers; b is the 7."""
PARAMS = {'b': 7}
ANSWER = 3364
VARIANTS = [{'b': 5}]


def solve(b=7):
    return (9 + b * b) ** 2


def check(b=7):
    best = None
    for p in range(-60, 61):
        for q in range(-60, 61):
            if p and q and 3 * p - b * q == 0:
                size = (3 * q + b * p) ** 2
                best = size if best is None else min(best, size)
    return best
