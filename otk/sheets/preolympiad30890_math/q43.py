"""ข้อ 43 — 5√2 + 3√2 = 8√2 = 4·2√2 = 4√8; unlike roots do not combine.

Option ข is p√2 + q√2 = 4√8. ``solve`` squares exactly; ``check`` uses decimals."""
from fractions import Fraction

PARAMS = {'p': 5, 'q': 3}
ANSWER = 'ข'
VARIANTS = [{'p': 6, 'q': 2}, {'p': 7, 'q': 1}, {'p': 5, 'q': 4}]


def solve(p=5, q=3):
    def adds(a, r, b, s, c, t):                  # a√r + b√s = c√t, squared: 2ab√(rs) must be rational
        rest = Fraction(c * c * t - a * a * r - b * b * s, 2 * a * b)
        return rest >= 0 and rest ** 2 == r * s

    rows = {'ก': (4, 3, 2, 5, 6, 15), 'ข': (p, 2, q, 2, 4, 8), 'ค': (5, 10, 3, 7, 15, 17), 'ง': (3, 2, 6, 3, 18, 6)}
    return ', '.join(k for k, row in rows.items() if adds(*row)) or 'ไม่มี'


def check(p=5, q=3):
    gaps = {'ก': 4 * 3 ** 0.5 + 2 * 5 ** 0.5 - 6 * 15 ** 0.5, 'ข': (p + q) * 2 ** 0.5 - 4 * 8 ** 0.5,
            'ค': 5 * 10 ** 0.5 + 3 * 7 ** 0.5 - 15 * 17 ** 0.5, 'ง': 3 * 2 ** 0.5 + 6 * 3 ** 0.5 - 18 * 6 ** 0.5}
    return ', '.join(k for k, g in gaps.items() if abs(g) < 1e-9) or 'ไม่มี'
