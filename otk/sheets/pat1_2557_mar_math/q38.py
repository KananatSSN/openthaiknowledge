"""ข้อ 38 — a + b = 1 and f(b) = b(b + a) + b = 2b = 10: b = 5, a = −4. The integral is 3 − 6 + 15 = 12.

f(1) = ``one`` and (f ∘ f)(0) = ``twice``. ``check`` finds b from two trial values and uses Simpson's rule."""
from fractions import Fraction

PARAMS = {'one': 2, 'twice': 10}
ANSWER = 12
VARIANTS = [{'twice': 4}, {'one': 5}, {'one': -1, 'twice': 3}]


def solve(one, twice):
    b = Fraction(twice, one)
    a = one - 1 - b
    return 3 + Fraction(3, 2) * a + 3 * b


def check(one, twice):
    def make(b):
        return lambda x: x * x + (one - 1 - b) * x + b
    gap = lambda b: make(b)(make(b)(0)) - twice          # linear in b
    b = Fraction(-gap(0), gap(1) - gap(0))
    f = make(b)
    assert f(1) == one and f(f(0)) == twice
    return Fraction(3, 6) * (f(-1) + 4 * f(Fraction(1, 2)) + f(2))
