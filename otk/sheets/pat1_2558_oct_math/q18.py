"""ข้อ 18 — for x ≤ 0, √(9 − x) ≥ 3, so g takes its second rule (ก). For 4 < x ≤ 6, 7 − x ≥ 1 gives 3 − x (ข); for x > 6 it is
below 1 and gives 9 − x (ค): all three are right.

g changes rule at ``edge`` (1) and the 6 in ข and ค is ``cut``. ``check`` tests sample points."""
import math

PARAMS = {'edge': 1, 'cut': 6}
ANSWER = 'กขค'
VARIANTS = [{'cut': 5}, {'cut': 7}, {'edge': 4}]


def solve(edge, cut):
    return ('ก' if edge <= 3 else '') + ('ข' if 7 - cut >= edge else '') + ('ค' if 7 - cut <= edge else '') or 'ไม่มี'


def check(edge, cut):
    f = lambda x: math.sqrt(9 - x) if x <= 0 else 7 - x
    g = lambda x: x + 2 if x < edge else x - 4
    same = lambda xs, h: all(abs(g(f(x)) - h(x)) < 1e-9 for x in xs)
    parts = (same([-k / 8 for k in range(400)], lambda x: math.sqrt(9 - x) - 4),
             same([4 + k / 8 for k in range(1, 8 * (cut - 4) + 1)], lambda x: 3 - x),
             same([cut + k / 8 for k in range(1, 200)], lambda x: 9 - x))
    return ''.join(n for n, t in zip('กขค', parts) if t) or 'ไม่มี'
