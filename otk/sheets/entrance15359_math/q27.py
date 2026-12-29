"""ข้อ 27 — aₙ = Σk²/Σk = (2n + 1)/3, so aₙ/n → 2/3.

``power`` is how the count of k grows: k appears k^power times. ``check`` takes aₙ/n at two large n and removes the 1/n term."""
from fractions import Fraction

PARAMS = {'power': 1}
ANSWER = Fraction(2, 3)
VARIANTS = [{'power': 0}, {'power': 2}]
TOL = 1e-6


def solve(power=1):
    return Fraction(power + 1, power + 2)


def check(power=1):
    def ratio(n):
        return sum(k ** (power + 1) for k in range(1, n + 1)) / sum(k ** power for k in range(1, n + 1)) / n
    return 2 * ratio(8000) - ratio(4000)
