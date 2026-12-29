"""ข้อ 44 — x = −5 solves x − 1 = −6; 0.5999… = 3/5, 0.767667… never repeats, and √((a − b)²) = |a − b|.

Option ข is x − 1 = ``r``. ``check`` tests each claim on numbers or digits."""
from fractions import Fraction

PARAMS = {'r': -6}
ANSWER = 'ข'
VARIANTS = [{'r': 4}, {'r': 0}, {'r': -20}]


def solve(r=-6):
    first = (Fraction(5, 10) + Fraction(9, 90)).denominator == 0      # 0.5999… = 3/5, a rational
    root = abs(1 - 2) == 1 - 2                                       # a = 1, b = 2
    return ', '.join(k for k, t in {'ก': first, 'ข': r + 1 - 1 == r, 'ค': False, 'ง': root}.items() if t)


def check(r=-6):
    digits = ''.join('7' + '6' * k for k in range(1, 60))
    periodic = any(digits[200:].startswith(digits[200 + p:]) for p in range(1, 400))
    close = abs(Fraction(int('5' + '9' * 30), 10 ** 31) - Fraction(3, 5)) < Fraction(1, 10 ** 30)
    truth = {'ก': not close, 'ข': any(x - 1 == r for x in range(-50, 51)), 'ค': periodic,
             'ง': all(((a - b) ** 2) ** 0.5 == a - b for a in range(4) for b in range(4))}
    return ', '.join(k for k, t in truth.items() if t)
