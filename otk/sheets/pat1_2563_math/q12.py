"""ข้อ 12 — splitting x² − 2x into even and odd parts gives f(x) = −2x and g(x) = −x². Then −4a = −100, a = 25,
g(25) = −625 and f(−625) = 1250.

The given difference is px² + qx and 10 is ``c``. ``check`` builds f and g from h(x) and h(−x)."""
from fractions import Fraction

PARAMS = {'p': 1, 'q': -2, 'c': 10}
ANSWER = 1250
VARIANTS = [{'c': 6}, {'p': 2}, {'p': -1, 'q': 4, 'c': 8}]


def solve(p, q, c):
    a = Fraction(-p * c * c, 2 * q)
    return -p * q * a * a


def check(p, q, c):
    h = lambda x: p * x * x + q * x
    f = lambda x: Fraction(h(x) - h(-x)) / 2
    g = lambda x: -Fraction(h(x) + h(-x)) / 2
    assert all(f(x) - g(x) == h(x) for x in range(-5, 6))
    gap = lambda a: f(c + a) - f(c - a) - g(c)
    a = gap(0) / (gap(0) - gap(1))                       # linear in a
    assert gap(a) == 0
    return f(g(a))
