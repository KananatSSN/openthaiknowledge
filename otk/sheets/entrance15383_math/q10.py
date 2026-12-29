"""ข้อ 10 — the difference of the sides is 1/(x² − 1), positive when |x| > 1.

``check`` tests quarters."""
from fractions import Fraction as F

PARAMS = {'c': 1}                               # x² + c on the right
ANSWER = '4'
VARIANTS = [{'c': -1}, {'c': 0}]


def solve(c=1):
    # x⁴ − (x² + c)(x² − 1) = (1 − c)x² + c
    if c == 1:
        return '4'
    # c = 0: x²/(x² − 1), also 0 at x = 0; c = −1: (2x² − 1)/(x² − 1), also good between −√½ and √½
    return 'ไม่มี'


def check(c=1):
    xs = [F(k, 4) for k in range(-40, 41)]
    good = [x for x in xs if x * x != 1 and x ** 4 / (x * x - 1) >= x * x + c]
    said = (xs, [x for x in xs if abs(x) != 1], [x for x in xs if abs(x) < 1], [x for x in xs if abs(x) > 1])
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == good) or 'ไม่มี'
