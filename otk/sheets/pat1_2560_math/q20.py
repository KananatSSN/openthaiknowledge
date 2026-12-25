"""ข้อ 20 — 60 of 80 above 15 makes Q₁ = 15; (Q₃ − 15)/(Q₃ + 15) = 1/3 gives Q₃ = 30, so the mean is 22.5 and
σ = (39 − 22.5)/1.5 = 11.

``check`` bisects for the mean, using the symmetry of the normal curve about it."""
from fractions import Fraction

PARAMS = {'coef': Fraction(1, 3), 'q1': 15, 'score': 39, 'z': Fraction(3, 2)}
ANSWER = 11
VARIANTS = [{'coef': Fraction(1, 4)}, {'q1': 20, 'score': 45}, {'coef': Fraction(1, 5), 'score': 36, 'z': 2}]


def solve(coef, q1, score, z):
    q3 = q1 * (1 + coef) / (1 - coef)
    return (score - (q1 + q3) / 2) / z


def check(coef, q1, score, z):
    lo, hi = float(q1), 100.0 * q1
    for _ in range(100):
        mu = (lo + hi) / 2
        lo, hi = (mu, hi) if (mu - q1) / mu < coef else (lo, mu)      # Q₃ − Q₁ = 2(μ − Q₁), Q₃ + Q₁ = 2μ
    return (score - lo) / z
