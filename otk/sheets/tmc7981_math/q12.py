"""ข้อ 12 — f⁻¹(x) = 19(x + 1)/(20(x − 1)), so k = 19/20, f(19/10) = 57/19 = 3 and g(3) = 2.

``check`` finds k from a value of f⁻¹ and evaluates; p is the 19."""
from fractions import Fraction

PARAMS = {'p': 19, 'm': 2}
ANSWER = 2
VARIANTS = [{'m': 3}]


def solve(p=19, m=2):
    # f(mk) = (m + 1)/(m − 1) and g of this is m
    return m


def check(p=19, m=2):
    def f(x):
        return (20 * x + p) / (20 * x - p)

    def g(x):
        return (x + 1) / (x - 1)
    # f(x) = 5 at x = f⁻¹(5): search the net of 40ths of p
    x, = [Fraction(p * j, 40) for j in range(-200, 201) if j != 2 and j != 0 and 20 * Fraction(p * j, 40) != p
          and f(Fraction(p * j, 40)) == 5]
    k = x / g(Fraction(5))
    return int(g(f(m * k)))
