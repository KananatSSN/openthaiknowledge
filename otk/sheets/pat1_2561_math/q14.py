"""ข้อ 14 — with t = √x the quotient is 2ᵗ·t(t³ − 8)/(t − 2) = 2ᵗ·t(t² + 2t + 4) → 4 · 2 · 12 = 96.

The base 2 is ``base`` and √x → ``t0``, with 2³ = 8 replaced by t0³. ``check`` averages the quotient on both sides."""
import math

PARAMS = {'base': 2, 't0': 2}
ANSWER = 96
TOL = 1e-6
VARIANTS = [{'t0': 1}, {'base': 3}, {'base': 5, 't0': 3}]


def solve(base, t0):
    return base ** t0 * 3 * t0 ** 3


def check(base, t0):
    def g(x):
        r = math.sqrt(x)
        return (base ** r * x * x - t0 ** 3 * base ** r * r) / (r - t0)
    h = 1e-4
    return (g(t0 * t0 + h) + g(t0 * t0 - h)) / 2
