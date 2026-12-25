"""ข้อ 15 — f(x) = x/(2 − x), f′ = 2/(2 − x)², f″ = 4/(2 − x)³. 2f′(4) − f(4) = 1 + 2 = 3 (ก); f″(−2) = 1/16 but
f(−½) = −1/5 (ข is wrong); f′ > 0 on (0, 2) (ค): ก and ค.

f⁻¹(x) = kx/(x + 1) with k ≥ 2, 4 is ``at`` and ``claim`` the 3. ``check`` inverts f⁻¹ and takes differences."""
from fractions import Fraction

PARAMS = {'k': 2, 'at': 4, 'claim': 3}
ANSWER = 'กค'
VARIANTS = [{'claim': 4}, {'at': 3, 'claim': 7}, {'k': 3, 'claim': 9}]


def solve(k, at, claim):
    f = lambda x: Fraction(x) / (k - x)
    d2 = lambda x: Fraction(2 * k) / (k - x) ** 3
    first = Fraction(2 * k, (k - at) ** 2) - f(at) == claim
    return ('ก' if first else '') + ('ข' if d2(f(at)) == f(d2(at)) else '') + 'ค'


def check(k, at, claim):
    def f(y):                                            # the x with kx = y(x + 1), a linear equation
        g = lambda x: k * x - y * (x + 1)
        return Fraction(g(0)) / (g(0) - g(1))
    h = Fraction(1, 10 ** 6)
    d = lambda x: (f(x + h) - f(x - h)) / (2 * h)
    d2 = lambda x: (f(x + h) + f(x - h) - 2 * f(x)) / (h * h)
    near = lambda a, b: abs(a - b) < Fraction(1, 10 ** 6)
    values = [f(Fraction(j, 50)) for j in range(1, 100)]
    return (('ก' if near(2 * d(at) - f(at), claim) else '') + ('ข' if near(d2(f(at)), f(d2(at))) else '')
            + ('ค' if all(a < b for a, b in zip(values, values[1:])) else '')) or 'ไม่มี'
