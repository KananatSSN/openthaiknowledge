"""ข้อ 165 — a₃ = 231·3 = 693 and a₄ = 231·5 = 1155 by (2), (3) and (4); then a₁ + a₂ = 33 · 21 leaves 8 + 13 and 10 + 11.

``check`` searches all quadruples; low is the bound 200."""
from math import gcd

PARAMS = {'low': 200}
ANSWER = ((264, 429, 693, 1155), (330, 363, 693, 1155))
VARIANTS = [{'low': 300}]


def solve(low=200):
    out = []
    for k in range(1, 11):
        if 33 * k > low and all(gcd(x, 21) == 1 for x in (k, 21 - k)):
            out.append((33 * k, 33 * (21 - k), 693, 1155))
    return tuple(out)


def check(low=200):
    out = []
    for c in range(low + 1, 1271):
        d = 2541 - 2 * c
        if d <= c or gcd(c, d) != 7 * 33 or any(d % (p * p) == 0 for p in range(2, 50)):
            continue
        for a in range(low + 1, c):
            b = c - a
            if a < b < c and gcd(a, b) == gcd(a, c) == gcd(b, c) == 33:
                out.append((a, b, c, d))
    return tuple(sorted(out))
