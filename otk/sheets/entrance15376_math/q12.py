"""ข้อ 12 — with u = √(x − 3) the first inequality is u² ≤ 2u, so A = [3, 7]; B = [−2, 3); they join up and do not overlap.

``check`` tests a grid of numbers in both sets."""
from math import sqrt

PARAMS = {'union': (-2, 7), 'overlap': (2.5, 3)}
ANSWER = 'ก'
VARIANTS = [{'union': (-2, 8)}, {'overlap': None}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(union=(-2, 7), overlap=(2.5, 3)):
    return _label(union == (-2, 7), overlap is None)


def check(union=(-2, 7), overlap=(2.5, 3)):
    xs = [i / 8 for i in range(-80, 161)]
    A = {x for x in xs if x >= 3 and 1 + sqrt(x - 3) >= sqrt(2 * x - 5) - 1e-12}
    B = {x for x in xs if x != 3 and (x + 2) / (x - 3) <= 0}
    said = {x for x in xs if overlap and overlap[0] <= x < overlap[1]}
    return _label(A | B == {x for x in xs if union[0] <= x <= union[1]}, A & B == said)
