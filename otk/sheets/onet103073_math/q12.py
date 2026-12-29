"""ข้อ 12 — Some sweets without sugar say nothing about A; yellow trousers do not make a footballer; ค is a chain of two "all" steps.

``every`` makes the first reason of ก speak of all sweets. The answer lists the valid arguments.
``check`` searches small worlds for a counterexample."""
from itertools import product

PARAMS = {'every': False}
ANSWER = 'ค'
VARIANTS = [{'every': True}]


def solve(every=False):
    return 'ก, ค' if every else 'ค'


def check(every=False):
    worlds = list(product(product((0, 1), repeat=2), repeat=3))          # three things, two properties each
    good = []
    # ก: every thing is a sweet of the canteen; property 0: has no sugar; A is thing 0
    quant = all if every else any
    if all(w[0][0] for w in worlds if quant(x[0] for x in w)):
        good.append('ก')
    # ข: students (footballer, yellow); เก่ง is thing 0
    if all(w[0][0] for w in worlds if all(y >= f for f, y in w) and w[0][1]):
        good.append('ข')
    # ค: teachers (maths, married, over 30)
    three = product(product((0, 1), repeat=3), repeat=2)
    if all(all(o >= m for m, _, o in w) for w in three if all(r >= m and o >= r for m, r, o in w)):
        good.append('ค')
    return ', '.join(good)
