"""ข้อ 6.1 — f(x) = 2x + 1 with the printed points xⱼ = (2j + 1)/(2n + 1): the right-end-point sum over j = 1…n is
Σ f(xⱼ)·2/(2n + 1) = 2n(4n + 5)/(2n + 1)² (the printed solution's sum).

The answer is the sum at n = 10 (900/441). ``solve`` uses the closed form; ``check`` adds the terms in exact arithmetic.
"""

from fractions import Fraction

PARAMS = {"n": 10}
ANSWER = 900 / 441
VARIANTS = [{"n": 1}, {"n": 4}, {"n": 100}]
TOL = 1e-12
NOTE = ("The paper's n is symbolic; recorded at n = 10. The printed partition starts at 1/(2n + 1), not 0, and the printed solution "
        "sums j = 1…n with right end points; the recorded sum is that one.")


def solve(n=10):
    return 2 * n * (4 * n + 5) / (2 * n + 1) ** 2


def check(n=10):
    x = [Fraction(2 * j + 1, 2 * n + 1) for j in range(n + 1)]
    return float(sum((2 * x[j] + 1) * (x[j] - x[j - 1]) for j in range(1, n + 1)))
