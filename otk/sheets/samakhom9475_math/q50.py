"""ข้อ 50 — Both sides tend to 3/2 = f(0), and f(1) is undefined, as is f(−2): option 4.

``check`` tests continuity numerically; c is the 3 in 2x² + 3x."""
from math import sqrt

PARAMS = {'c': 3}
ANSWER = '4'
VARIANTS = [{'c': 5}]


def solve(c=3):
    # the left limit at 0 is c/2; f(−2) is undefined for both values
    return '4' if c == 3 else 'ไม่มี'


def check(c=3):
    def f(x):
        return (2 * x * x + c * x) / (x * x + 2 * x) if x < 0 else (x + 2 * sqrt(x) - 3) / (x * x + x - 2)

    def continuous(p):
        try:
            value = f(p)
        except ZeroDivisionError:
            return False
        return all(abs(f(p + h) - value) < 1e-3 for h in (1e-8, -1e-8))
    zero, one, two = continuous(0), continuous(1), continuous(-2)
    good = (zero and one, two and zero, two and not zero, zero and not one)
    return ', '.join(k for k, ok in zip('1234', good) if ok) or 'ไม่มี'
