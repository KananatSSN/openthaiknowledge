"""ข้อ 29 — A = 0, B = 1, C = 2, D = 3, E = 5, F = 6, G = 9.

``check`` tests every rising choice of digits; k is the factor before the last product."""
from itertools import combinations

PARAMS = {'k': 1}
ANSWER = 71
VARIANTS = [{'k': 2}]


def solve(k=1):
    # E + E = 10 with A = 0, and G - D - 1 = E; then BC * E0 = F00 and GB0 = DE * CF
    for d in range(3, 9):
        e, g = 5, d + 6
        for b in range(1, d):
            for c in range(b + 1, d):
                f, r = divmod((10 * b + c) * e, 10)
                if r == 0 and e < f < g < 10 and (10 * d + e) * (10 * c + f) == 100 * g + 10 * b:
                    return b * c + d * e + k * f * g
    return None


def check(k=1):
    out = set()
    for t in combinations(range(10), 7):
        a, b, c, d, e, f, g = t
        if 10 * g + a - 10 * d - e == 11 * e and (10 * b + c) * (10 * e + a) == 100 * f + 11 * a and (10 * d + e) * (10 * c + f) == 100 * g + 10 * b + a:
            out.add(a + b * c + d * e + k * f * g)
    return out.pop() if len(out) == 1 else None

