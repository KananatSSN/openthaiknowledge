"""ข้อ 2 — A is x < −1 or x > 9 and B is x ≥ 1, so A − B = (−∞, −1).

``check`` compares the sets on a fine grid that has the end points."""
from math import sqrt

PARAMS = {'k': 1}                               # √(x + 3) − √x ≤ k
ANSWER = '4'
VARIANTS = [{'k': 0}]


def solve(k=1):
    # with k = 0 the set B is empty
    return '4' if k == 1 else 'ไม่มี'


def check(k=1):
    xs = [i / 10 for i in range(-200, 201)]
    A = {x for x in xs if abs(x - 4) > 5}
    B = {x for x in xs if x >= 0 and sqrt(x + 3) - sqrt(x) <= k + 1e-12}
    said = ({x for x in xs if x < -1 or x > 1}, {x for x in xs if x > 9}, {x for x in xs if 1 <= x < 9},
            {x for x in xs if x < -1})
    true = (A | B, set(xs) - (A & B), B - A, A - B)
    return ', '.join(str(i) for i, (t, s) in enumerate(zip(true, said), 1) if t == s) or 'ไม่มี'
