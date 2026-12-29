"""ข้อ 30 — For 0 < x < 1, ln x = 2.30 log x is less than log x.

``check`` tests numbers."""
from math import floor, log, log10

PARAMS = {'low': 0.001}                         # x starts here in statement 3
ANSWER = '3'
VARIANTS = [{'low': 1}]


def solve(low=0.001):
    return '3' if low < 1 else 'ไม่มี'


def check(low=0.001):
    A = (0.2, 0.5, 1, 1.5, 3)
    X = [k / 4 for k in range(-8, 9)]
    one = all((len({a ** x for x in X}) == 1) == (a == 1) for a in A)
    two = all(len({a ** x for x in X}) == len(X) and min(a ** x for x in X) > 0 and abs(a ** (log(5) / log(a)) - 5) < 1e-9 for a in A if a != 1)
    three = all(log(x) >= log10(x) for x in (low * 1.5 ** k for k in range(40)))
    four = all(isinstance(floor(log10(n)), int) for n in (0.0004, 0.3, 1, 7, 12345))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
