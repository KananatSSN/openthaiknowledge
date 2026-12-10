"""ข้อ 6.1 — P = {j²/n²}: Δxⱼ = (j² − (j − 1)²)/n² = (2j − 1)/n², and ‖P‖ = Δxₙ = (2n − 1)/n² → 0.

The answer is (Δx₁, …, Δxₙ) for n = 4. ``solve`` uses the closed form; ``check`` subtracts the partition points in exact arithmetic.
"""

from fractions import Fraction

PARAMS = {"n": 4}
ANSWER = (1 / 16, 3 / 16, 5 / 16, 7 / 16)
VARIANTS = [{"n": 1}, {"n": 3}, {"n": 10}]
TOL = 1e-12
NOTE = "The paper's n is symbolic; recorded at n = 4. That ‖P‖ = (2n − 1)/n² → 0 is the proof part."


def solve(n=4):
    return tuple((2 * j - 1) / n ** 2 for j in range(1, n + 1))


def check(n=4):
    x = [Fraction(j * j, n * n) for j in range(n + 1)]
    return tuple(float(x[j] - x[j - 1]) for j in range(1, n + 1))
