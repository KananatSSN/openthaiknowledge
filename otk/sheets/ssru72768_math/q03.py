"""ข้อ 3 — A = {1 − n/(n² + b) : n ∈ N} (b = 1): n/(n² + b) = 1/(n + b/n) is largest where n + b/n is least (n nearest √b) and tends to 0,
so inf A = 1 − 1/2 = 1/2 (n = 1) and sup A = 1 (not attained).

The answer is (inf, sup). ``solve`` compares the two integers around √b; ``check`` scans n up to 20000 in exact arithmetic and takes the
sup as the rounded 10⁹-th term.
"""

import math
from fractions import Fraction

PARAMS = {"b": 1}
ANSWER = (0.5, 1.0)
VARIANTS = [{"b": 5}, {"b": 10}, {"b": 2}]
TOL = 1e-6


def solve(b=1):
    r = math.isqrt(b)
    best = max((Fraction(n, n * n + b) for n in {max(r, 1), r + 1}))
    return (float(1 - best), 1.0)


def check(b=1):
    m = min(1 - Fraction(n, n * n + b) for n in range(1, 20001))
    return (float(m), round(1 - 10 ** 9 / (10 ** 18 + b), 6))
