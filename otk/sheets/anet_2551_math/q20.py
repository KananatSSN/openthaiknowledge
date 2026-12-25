"""ข้อ 20 — f = ½(x³ − 3x) + 1: f(−2) = 0 = f(1) is the least value and f(2) = 2 = f(−1) the largest. Both are right.

``e`` is the end 2 of the interval [−e, e]. The answer is (ก, ข). ``check`` compares values at 100ths."""
from fractions import Fraction

PARAMS = {'e': 2}
ANSWER = (True, True)
VARIANTS = [{'e': Fraction(3, 2)}, {'e': Fraction(5, 2)}, {'e': 1}]


def solve(e):
    # x³ − 3x comes back to its value at 1 at −2 and to its value at −1 at 2
    return e >= 2, e >= 2


def check(e):
    # f′ = 3a(x² − 1), f(0) = 1 and f(1) = 0 fix a
    a = Fraction(1, 2)
    f = lambda x: a * (x ** 3 - 3 * x) + 1
    assert f(1) == 0 and f(0) == 1
    X = [e * Fraction(k, 100) for k in range(-100, 101)] + [Fraction(1), Fraction(-1)]
    return all(f(-e) <= f(x) for x in X), all(f(e) >= f(x) for x in X)
