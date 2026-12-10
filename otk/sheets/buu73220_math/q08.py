"""ข้อ 8 — ∫₀¹ x^{−p} dx (p = 2/3) = [x^{1−p}/(1 − p)]₀¹ = 1/(1 − p) = 3 (p < 1, so it converges).

The answer is 3. ``check`` sums Gauss quadrature over the dyadic pieces [2^{−j−1}, 2^{−j}], j < 120.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"p": 2 / 3}
ANSWER = 3.0
VARIANTS = [{"p": 0.5}, {"p": 0.25}, {"p": 0.75}]
TOL = 1e-8


def solve(p=2 / 3):
    return 1 / (1 - p)


def check(p=2 / 3):
    return sum(gauss(lambda x: x ** -p, 2.0 ** (-j - 1), 2.0 ** -j) for j in range(400))
