"""ข้อ 35 — (1/2)ˣ falls, so 2 fails for 0 < a < 1.

``check`` takes differences."""
from math import pi, sin, sqrt

PARAMS = {'low': 0}                             # a > low in statement 2
ANSWER = '2'
VARIANTS = [{'low': 1}]


def solve(low=0):
    return '2' if low < 1 else 'ไม่มี'


def check(low=0):
    e = 1e-5

    def d(f, x):
        return (f(x + e) - f(x - e)) / (2 * e)

    def curve(x):
        return x / 2 + sin(x) / 4               # its slope stays between 0 and 1
    X = [k / 10 for k in range(-20, 21)]
    one = all(0 < d(curve, x) < 1 for x in X) and all(curve(a) < curve(b) for a, b in zip(X, X[1:]))
    two = all(d(lambda x, a=a: a ** x, t) > 0 for a in (0.3, 0.5, 1.5, 4) if a > low for t in (-1, 0, 2))
    three = abs(d(lambda x: 1 / sin(x), pi / 2)) < 1e-6
    four = abs(d(lambda x: sqrt(1 - x * x), 0)) < 1e-6
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
