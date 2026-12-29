"""ข้อ 23 — Options 3 and 4 are geometric; 1 + 2 + … + 2¹⁹⁹ has 200 terms and 1/5 + … + 1/5¹⁹⁹ (odd powers) has 100.

The answer lists the options that are geometric with ``count`` terms. ``check`` builds the terms and tests the ratios."""
from fractions import Fraction

PARAMS = {'count': 100}
ANSWER = '4'
VARIANTS = [{'count': 200}, {'count': 50}]


def solve(count=100):
    terms = {3: 199 + 1, 4: (199 + 1) // 2}      # last exponent n − 1 = 199 and 2n − 1 = 199
    return ', '.join(str(i) for i, n in terms.items() if n == count) or 'ไม่มี'


def check(count=100):
    series = ([Fraction(k) for k in range(1, 200, 2)], [Fraction(1, k) for k in range(1, 200, 2)],
              [Fraction(2) ** k for k in range(200)], [Fraction(1, 5 ** k) for k in range(1, 200, 2)])
    return ', '.join(str(i) for i, s in enumerate(series, 1)
                     if len(s) == count and len({b / a for a, b in zip(s, s[1:])}) == 1) or 'ไม่มี'
