"""ข้อ 18 — g′(x) = 2(f(x) − 1)f′(x), so 1 = 2(f(1) − 1) and f(1) = 1.5.

``df`` and ``dg`` are f′(1) and g′(1). ``check`` moves f(1) until the numerical slope of g fits."""
from fractions import Fraction

PARAMS = {'df': 1, 'dg': 1}
ANSWER = Fraction(3, 2)
VARIANTS = [{'dg': 4}, {'df': 2}, {'df': -1, 'dg': 3}]


def solve(df, dg):
    return 1 + Fraction(dg, 2 * df)


def check(df, dg):
    h = lambda x: x * x + 4
    e = Fraction(1, 1000)

    def slope(v):                                         # f(x) = v + df·(x − 1) near 1
        g = lambda x: h(v + df * (x - 1) - 1)
        return (g(1 + e) - g(1 - e)) / (2 * e)
    s0, s1 = slope(Fraction(0)), slope(Fraction(1))
    return (dg - s0) / (s1 - s0)
