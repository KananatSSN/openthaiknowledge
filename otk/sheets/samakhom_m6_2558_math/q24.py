"""ข้อ 24 — the weights 2, 3, 1 and ½ at −2, 2, 5 and 7 balance at 2: f(2) = 8 + 0 + 3 + 2.5 = 13.5.

``terms`` holds (weight, place). ``solve`` finds where half the weight is reached; ``check`` narrows an interval by thirds."""
from fractions import Fraction

PARAMS = {'terms': ((2, -2), (3, 2), (1, 5), (Fraction(1, 2), 7))}
ANSWER = Fraction(27, 2)
VARIANTS = [{'terms': ((1, 0), (1, 4), (3, 9))}, {'terms': ((5, 1), (2, 3), (2, 8))}, {'terms': ((1, -3), (2, 0), (2, 1), (1, 6))}]


def solve(terms):
    half, seen = Fraction(sum(w for w, _ in terms)) / 2, 0
    for w, place in sorted(terms, key=lambda t: t[1]):
        seen += w
        if seen >= half:
            return sum(v * abs(place - p) for v, p in terms)
    return None


def check(terms):
    f = lambda x: sum(float(w) * abs(x - p) for w, p in terms)
    lo, hi = -50.0, 50.0
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if f(a) > f(b) else (lo, b)
    return f(lo)
