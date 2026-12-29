"""ข้อ 12 — r is the pair of lines y = ±3x/2. For r₃ take y = 3x/2 on [−1, 1]: its inverse is a function.

``check`` builds the relations on a grid."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'word': 'any'}                        # 3 speaks of any r₃, or only of r₃ = r on [−1, 1]
ANSWER = '3'
VARIANTS = [{'word': 'all of r'}]


def solve(word='any'):
    return '3' if word == 'any' else 'ไม่มี'


def check(word='any'):
    X = [F(k, 2) for k in range(-6, 7)]

    def r(x, y):
        return x * x / 4 - y * y / 9 == 0
    one = all(r(2 * x / 3, x) for x in X)       # y = 2x/3 lies in the inverse
    two = all(r(x, 3 * x / 2) for x in X)
    S = [F(k, 2) for k in range(-2, 3)]
    if word == 'any':                           # one or two y for each x
        some = product((F(3, 2), F(-3, 2)), repeat=len(S))
        sets = [{(x, m * x) for x, m in zip(S, c)} for c in some]
    else:
        sets = [{(x, s * x) for x in S for s in (F(3, 2), F(-3, 2))}]
    three = all(len({y for x, y in q}) < len(q) for q in sets)
    four = all(r(x, y) == (2 * y == 3 * x or 2 * y == -3 * x) for x in X for y in X)
    five = all(r(x, F(3, 2) * abs(x)) for x in X)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if not v) or 'ไม่มี'
