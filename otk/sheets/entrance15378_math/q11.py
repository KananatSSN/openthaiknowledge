"""ข้อ 11 — A = [1, ∞), B′ = [−5, 9], so A − B′ = (9, ∞) and B′ − A = [−5, 1).

``check`` compares each option with the sets on a grid."""
from math import sqrt

PARAMS = {'r': 7}
ANSWER = '3'
VARIANTS = [{'r': 5}]


def solve(r=7):
    return '3' if 2 + r == 9 else 'ไม่มี'       # options 1, 2 and 4 all mistake an end


def check(r=7):
    xs = [i / 4 for i in range(-80, 161)]
    A = {x for x in xs if x >= 0 and sqrt(x + 3) - sqrt(x) <= 1 + 1e-12}
    out = {x for x in xs if not abs(x - 2) > r}
    said = ((A, {x for x in xs if x > 0}), (out, {x for x in xs if -5 < x < 9}),
            (A - out, {x for x in xs if x > 9}), (out - A, {x for x in xs if -5 < x < -1}))
    return ', '.join(str(i) for i, (p, q) in enumerate(said, 1) if p == q) or 'ไม่มี'
