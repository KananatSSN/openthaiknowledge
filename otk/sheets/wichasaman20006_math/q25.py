"""ข้อ 25 — (aᵏ + 1)² = a²ᵏ + 2aᵏ + 1, so Sₙ − n → a²/(1 − a²) + 2a/(1 − a) = (3a² + 2a)/(1 − a²) (choice 5).

The answer is a formula; the solver evaluates it at a = 1/2 (7/3). ``check`` adds the series itself."""
from fractions import Fraction

PARAMS = {'a': Fraction(1, 2)}
ANSWER = Fraction(7, 3)
TOL = 1e-9
VARIANTS = [{'a': Fraction(-1, 2)}, {'a': Fraction(1, 3)}, {'a': Fraction(9, 10)}]


def solve(a=Fraction(1, 2)):
    return (3 * a * a + 2 * a) / (1 - a * a)


def check(a=Fraction(1, 2)):
    a = float(a)
    return sum((a ** k + 1) ** 2 - 1 for k in range(1, 2000))
