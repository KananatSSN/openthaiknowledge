"""ข้อ 4 — 2A + B pairs into Σ a^(2j−1)(3 − a), so 2A + B ≥ 0 exactly when a ≤ 3: the set is (0, 3].

The answer is (0, b) meaning the interval (0, b], for pA + qB. ``check`` evaluates the sign numerically (scaled for large a) and bisects
the boundary."""

from fractions import Fraction

PARAMS = {'p': 2, 'q': 1, 'N': 2024}
ANSWER = (0, 3)
VARIANTS = [{'p': 3}, {'p': 5, 'q': 3}, {'p': 3, 'q': 2}]
TOL = 1e-6


def solve(p=2, q=1, N=2024):
    v = Fraction(p + q, p - q)
    return (0, int(v) if v.denominator == 1 else float(v))


def check(p=2, q=1, N=2024):
    import math
    def sign(a):
        # sum over k of c_k a^k, scaled by a^-N when a > 1
        sc = -N * math.log(a) if a > 1 else 0.0
        tot = 0.0
        for k in range(1, N + 1):
            ck = p * (1 if k % 2 else -1) + q
            tot += ck * math.exp(k * math.log(a) + sc)
        return tot
    lo, hi = 1.0001, 50.0
    assert sign(lo) > 0 and sign(hi) < 0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sign(m) >= 0 else (lo, m)
    v = round(lo, 6)
    return (0, int(round(v)) if abs(v - round(v)) < 1e-5 else v)
