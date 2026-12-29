"""ข้อ 1 — ข is −2, 2, 5; the others hold 1.5, ∛9 or 2/3. The answer is the option whose numbers are all integers.

``swap`` replaces the first number of option ข. ``solve`` works with exact squares and cubes,
``check`` with decimals."""
from fractions import Fraction

PARAMS = {'swap': Fraction(-2)}
ANSWER = 'ข'
VARIANTS = [{'swap': Fraction(7)}, {'swap': Fraction(1, 3)}, {'swap': Fraction(-9, 3)}]


def solve(swap=Fraction(-2)):
    def is_cube(n):
        return any(k ** 3 == n for k in range(n + 1))

    options = {
        'ก': all(v.denominator == 1 for v in (Fraction(2), Fraction(-3), Fraction(3, 2))),
        'ข': swap.denominator == 1,                          # √4 = 2 and |−5| = 5
        'ค': Fraction(3) / Fraction(3, 2) == 2 and is_cube(9),
        'ง': all(v.denominator == 1 for v in (Fraction(4, 2), Fraction(2, 3), Fraction(-3))),
    }
    return ', '.join(k for k, t in options.items() if t) or 'ไม่มี'


def check(swap=Fraction(-2)):
    rows = {'ก': (2, -3, 1.5), 'ข': (float(swap), 4 ** 0.5, abs(-5)),
            'ค': (3 / 1.5, 4 ** 1.5, 9 ** (1 / 3)), 'ง': (4 / 2, 2 * (1 / 3), -3)}
    return ', '.join(k for k, row in rows.items() if all(abs(v - round(v)) < 1e-9 for v in row)) or 'ไม่มี'
