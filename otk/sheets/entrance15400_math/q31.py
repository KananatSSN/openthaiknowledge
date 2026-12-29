"""ข้อ 31 — Near x = 1 the inside is negative, so f(x) = −x² + 4x − 2 and f′(1) = 2.

``check`` takes differences and tests polynomials with a₄ ≠ 0."""
from itertools import product

PARAMS = {'v': -2}                              # f′(1) in statement 1
ANSWER = '1'
VARIANTS = [{'v': 2}]


def solve(v=-2):
    return '1' if v != 2 else 'ไม่มี'


def check(v=-2):
    e = 1e-5

    def d(f, x):
        return (f(x + e) - f(x - e)) / (2 * e)
    one = abs(d(lambda x: abs(x * x - 4 * x + 2), 1) - v) < 1e-6
    two = abs(d(lambda t: 1 + 4 * t - t * t, 2)) < 1e-6
    three = 2 * 2 + 2 ** 2 - 2 ** 3 == 0

    def p(a, x):
        return sum(c * x ** k for k, c in enumerate(a))
    four = all(any(p(a, -x) != -p(a, x) for x in (0, 1, 2, 3)) for a in product((-2, 0, 1), repeat=5) if a[4])
    return ', '.join(str(i) for i, t in enumerate((one, two, three, four), 1) if not t) or 'ไม่มี'
