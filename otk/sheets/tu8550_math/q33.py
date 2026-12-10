"""ข้อ 33 — r + w + rw = 79 means (r + 1)(w + 1) = 80, and the nearly equal split is 8 × 10: 7 red and 9 white, whose
probabilities differ by 2/16 = 1/8.

The answer is the difference. ``check`` tries every pair."""

from fractions import Fraction

PARAMS = {'s': 79}
ANSWER = 0.125
VARIANTS = [{'s': 98}, {'s': 119}, {'s': 34}]
TOL = 1e-12


def solve(s=79):
    import math
    N = s + 1
    f = max(d for d in range(1, math.isqrt(N) + 1) if N % d == 0)
    r, w = f - 1, N // f - 1
    return float(Fraction(abs(w - r), r + w))


def check(s=79):
    best = min(((r, w) for r in range(1, s) for w in range(r, s) if r + w + r * w == s), key=lambda t: t[1] - t[0])
    r, w = best
    return (w - r) / (r + w)
