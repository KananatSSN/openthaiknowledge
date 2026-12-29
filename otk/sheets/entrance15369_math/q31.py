"""ข้อ 31 — F takes the values n/(|n| + 1) for whole n, 0 and negatives too, so R_F is not (0, 1).

``check`` samples both compositions."""
from math import ceil

PARAMS = {'ask': False}
ANSWER = '2'
VARIANTS = [{'ask': True}]


def solve(ask=False):
    return '2' if not ask else '1, 3, 4'


def check(ask=False):
    def f(x):
        return x / (abs(x) + 1)
    xs = [k / 16 for k in range(-400, 401)]
    F = [f(ceil(x)) for x in xs]
    truth = (len(F) == len(xs), all(0 < v < 1 for v in F), all(ceil(f(x)) == 1 for x in xs if x > 0),
             all(ceil(f(x)) == 0 for x in xs if x < 0))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t == ask)
