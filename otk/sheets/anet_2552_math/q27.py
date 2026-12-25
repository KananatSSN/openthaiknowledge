"""ข้อ 27 — n = 1 always works; otherwise n² + 9 = n³ − 9, n = 3. B is empty. 1 + 3 = 4.

9 is ``k``. ``check`` compares the powers for n up to 12."""
from fractions import Fraction

PARAMS = {'k': 9}
ANSWER = 4
VARIANTS = [{'k': 2}, {'k': 24}, {'k': 5}]


def solve(k):
    return 1 + sum(n for n in range(2, 2 * k + 2) if n * n * (n - 1) == 2 * k)


def check(k):
    return sum(n for n in range(1, 13) if Fraction(n) ** (n * n + k) == Fraction(n) ** (n ** 3 - k))
