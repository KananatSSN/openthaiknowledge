"""ข้อ 22 — (a + b) ÷ (c/(a − b)) = (a + b)(a − b)/c = (a² − b²)/c.

The answer is the option equal to the expression at the sample a, b, c. ``solve`` uses the simplified
form, ``check`` the compound fraction with decimals."""
from fractions import Fraction

PARAMS = {'a': 7, 'b': 3, 'c': 5}
ANSWER = 'ข'
VARIANTS = [{'a': 2, 'b': -5}, {'c': -4}, {'a': 1, 'b': 6, 'c': 9}]


def solve(a=7, b=3, c=5):
    value = Fraction(a * a - b * b, c)
    options = (Fraction(a + b, c * (a - b)), Fraction(a * a - b * b, c),
               Fraction(a - b, c * (a + b)), Fraction(c, a * a - b * b))
    return ', '.join(k for k, v in zip('กขคง', options) if v == value)


def check(a=7, b=3, c=5):
    value = (a + b) / (c / (a - b))
    options = ((a + b) / (a * c - b * c), (a ** 2 - b ** 2) / c, (a - b) / (a * c + b * c), c / (a ** 2 - b ** 2))
    return ', '.join(k for k, v in zip('กขคง', options) if abs(v - value) < 1e-9)
