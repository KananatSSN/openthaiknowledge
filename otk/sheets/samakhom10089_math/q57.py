"""ข้อ 57 — w = 1/(z − i) lies on both circles, so w = −1 + i, z + 1 = (1 + i)/2 and the power is (i/2)¹⁰⁰⁰ = 1/2¹⁰⁰⁰.

``check`` finds w by a search and multiplies exactly; the answer is the exponent form, n is the power."""
from fractions import Fraction

PARAMS = {'n': 2000}
ANSWER = '1/2^1000'
VARIANTS = [{'n': 16}]


def solve(n=2000):
    assert n % 8 == 0
    return f'1/2^{n // 2}'


def check(n=2000):
    grid = [Fraction(k, 2) for k in range(-6, 7)]
    found = [(a, b) for a in grid for b in grid if (a, b) != (0, 0) and (a + 1) ** 2 + b * b == 1 and a * a + (b - 1) ** 2 == 1]
    assert len(found) == 1
    a, b = found[0]
    size = a * a + b * b
    x, y = a / size + 1, -b / size + 1       # z + 1 = 1/w + i + 1
    u, v = Fraction(1), Fraction(0)
    for _ in range(n):
        u, v = u * x - v * y, u * y + v * x
    assert v == 0 and u.numerator == 1
    power = u.denominator.bit_length() - 1
    assert u.denominator == 2 ** power
    return f'1/2^{power}'
