"""ข้อ 30 — putting x − g(y) for x: f(x) = 2x + y + 15 − 2g(y), so g(y) = y/2 + k and f(x) = 2x + 15 − 2k. (g ∘ f)(x) = x + 7.5, not
2x + 15, and g(25 + f(57)) = 77, not 75. Both are wrong.

15 is ``c``, ``line`` the (2, 15) of ก and ``value`` the 75. ``check`` tests several k."""
from fractions import Fraction

PARAMS = {'c': 15, 'line': (2, 15), 'value': 75}
ANSWER = 'ไม่มี'
VARIANTS = [{'value': 77}, {'line': (1, Fraction(15, 2))}, {'c': 11, 'line': (1, Fraction(11, 2))}]


def solve(c, line, value):
    half = Fraction(c, 2)
    return ('ก' if tuple(line) == (1, half) else '') + ('ข' if Fraction(25, 2) + 57 + half == value else '') or 'ไม่มี'


def check(c, line, value):
    first = second = True
    points = [Fraction(j, 2) for j in range(-6, 7)]
    for k in (-4, 0, 1, Fraction(7, 3)):
        g = lambda y, k=k: Fraction(y) / 2 + k
        f = lambda x, k=k: 2 * x + c - 2 * k
        assert all(f(x + g(y)) == 2 * x + y + c for x in points for y in points)
        first &= all(g(f(x)) == line[0] * x + line[1] for x in points)
        second &= g(25 + f(57)) == value
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
