"""ข้อ 12 — θ = 90° gives P = Q = 1 and no tan θ, so (1) is false; P and tan θ give cos² θ, then cos θ and sin θ, so (2) is true.

(1) fails only where cos θ = 0. ``k`` and ``m`` = 1 multiply cos θ in P and sin θ in Q. The answer is ((1), (2)). ``check`` looks for
counterexamples."""
import math
from fractions import Fraction

PARAMS = {'k': 1, 'm': 1}
ANSWER = (False, True)
VARIANTS = [{'k': 0}, {'m': 0}, {'k': 2, 'm': 3}]


def solve(k, m):
    # θ = 90° always breaks (1); with k = 0 only sin² θ and cos² θ are known
    return False, k != 0 or m == 0


def check(k, m):
    rational = lambda v: v is not None and abs(v - Fraction(v).limit_denominator(5000)) < 1e-12
    parts = [Fraction(p, q) for q in range(1, 9) for p in range(q + 1)]
    pairs = [(float(c), math.sqrt(1 - c * c)) for c in parts] + [(math.sqrt(1 - c * c), float(c)) for c in parts]
    pairs += [(1 / math.sqrt(1 + t * t), t / math.sqrt(1 + t * t)) for t in parts]
    good = [True, True]
    for c, s in pairs:
        P, Q, R = s * s + k * c, c * c + m * s, None if c == 0 else s / c
        if rational(P) and rational(Q) and not rational(R):
            good[0] = False
        if rational(P) and rational(R) and not rational(Q):
            good[1] = False
    return tuple(good)
