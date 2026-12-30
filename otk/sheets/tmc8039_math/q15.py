"""ข้อ 15 — The numerator is (x³ − y³)/(xy) and the denominator (x² + xy + y²)/(x²y²), so the quotient is xy(x − y).

``check`` compares the options at several points; e is the exponent 2 of the numerator."""
from fractions import Fraction

PARAMS = {'e': 2}
ANSWER = 3
VARIANTS = [{'e': 1}]


def solve(e=2):
    # numerator (x^(e+1) − y^(e+1))/(xy)
    return 3 if e == 2 else 'x²y²' if e < 0 else 'xy(x² − y²)/(x² + xy + y²)'


def check(e=2):
    def f(x, y):
        x, y = Fraction(x), Fraction(y)
        return (x ** e / y - y ** e / x) / (1 / x ** 2 + 1 / (x * y) + 1 / y ** 2)
    def s(x, y):
        return x * x + x * y + y * y
    options = {1: lambda x, y: Fraction(x * x - y * y, x * y * s(x, y)), 2: lambda x, y: Fraction(x * y * (x - y) ** 3, s(x, y)),
               3: lambda x, y: x * y * (x - y), 4: lambda x, y: x - y, 5: lambda x, y: Fraction(x - y, x * y * s(x, y)),
               'xy(x² − y²)/(x² + xy + y²)': lambda x, y: Fraction(x * y * (x * x - y * y), s(x, y))}
    for k, g in options.items():
        if all(f(x, y) == g(x, y) for x, y in ((2, 1), (3, 1), (5, 2), (7, 3))):
            return k

