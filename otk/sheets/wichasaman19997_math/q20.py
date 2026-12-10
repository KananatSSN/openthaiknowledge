"""ข้อ 20 — Σaₙ = a/(1 − r) = 1 and Σ(−1)ⁿaₙ = −a/(1 + r) = −2/3, so Σaₙ² = a²/(1 − r²) = 1 · 2/3 = 2/3.

The answer is Σaₙ² from S = Σaₙ and T = Σ(−1)ⁿaₙ. ``check`` recovers a and r and adds the squares."""

from fractions import Fraction

PARAMS = {'S': 1, 'T': Fraction(-2, 3)}
ANSWER = Fraction(2, 3)
TOL = 1e-9
VARIANTS = [{'T': Fraction(-3, 4)}, {'S': 4, 'T': -2}, {'S': Fraction(1, 2), 'T': Fraction(-5, 6)}]


def solve(S=1, T=Fraction(-2, 3)):
    return S * -T


def check(S=1, T=Fraction(-2, 3)):
    # a = S(1 − r) = −T(1 + r)
    r = Fraction(S + T, S - T)
    a = S * (1 - r)
    assert abs(r) < 1
    total, term = 0.0, float(a * a)
    for _ in range(5000):
        total += term
        term *= float(r * r)
    return total
