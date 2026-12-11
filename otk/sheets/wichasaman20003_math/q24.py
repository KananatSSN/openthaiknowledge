"""ข้อ 24 — aₙ = 1/n − 2/(n(n + 2)), so aₙ/n = 1/(n(n + 2)) and the sum telescopes to ½(1 + ½) = 3/4.

The answer is Σ aₙ/n with aₙ = ∫ₙ^(n(n + k)/k) dx/x². ``solve`` telescopes Σ 1/(n(n + k)); ``check`` adds many
terms of the integral directly and adds the tail estimate."""

from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = Fraction(3, 4)
TOL = 1e-6
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 5}]


def solve(k=2):
    # 1/n − k/(n(n + k)) over n gives 1/(n(n + k)); Σ = (1/k)(1 + 1/2 + … + 1/k)
    return Fraction(1, k) * sum(Fraction(1, j) for j in range(1, k + 1))


def check(k=2):
    total = 0.0
    N = 200000
    for n in range(1, N + 1):
        upper = n * (n + k) / k
        a = 1 / n - 1 / upper                         # ∫ dx/x² = 1/lower − 1/upper
        total += a / n
    return total + 1 / N                              # tail Σ_{n>N} 1/n² ≈ 1/N
