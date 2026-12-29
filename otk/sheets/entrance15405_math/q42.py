"""ข้อ 42 — ln x needs x > 0, and there eˣ + ln x rises from −∞ through 0 to +∞.

``check`` reads the shape from values: the side of the Y axis, the direction and the signs."""
from math import exp, log

PARAMS = {'f': 'exp+log'}
ANSWER = '4'
VARIANTS = [{'f': 'exp'}, {'f': 'exp(-x)'}]


def solve(f='exp+log'):
    return {'exp+log': '4', 'exp': '3', 'exp(-x)': '2'}[f]


def check(f='exp+log'):
    g = {'exp+log': lambda x: exp(x) + log(x), 'exp': exp, 'exp(-x)': lambda x: exp(-x)}[f]
    X, Y = [k / 10 - 0.0501 for k in range(-20, 21)], []
    for x in X:
        try:
            Y.append((x, g(x)))
        except ValueError:
            pass
    left = any(x < 0 for x, _ in Y)
    v = [y for _, y in Y]
    up = all(a < b for a, b in zip(v, v[1:]))
    if not left:
        return '4' if up and v[0] < 0 < v[-1] else '5'
    if min(v) > 0:
        return '3' if up else '2'
    return '1'
