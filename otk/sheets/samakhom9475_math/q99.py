"""ข้อ 99 — (1) is 105° against 75°, false; (2) is −15° on both sides, true.

``check`` evaluates both; turn = True writes π − arcsin(…) on the right side of (1)."""
from math import acos, asin, pi, sqrt

PARAMS = {'turn': False}
ANSWER = '2'
VARIANTS = [{'turn': True}]


def solve(turn=False):
    return '1, 2' if turn else '2'


def check(turn=False):
    t = (sqrt(3) + 1) / (2 * sqrt(2))
    right = pi - asin(t) if turn else asin(t)
    one = abs(asin(sqrt(3) / 2) + asin(1 / sqrt(2)) - right) < 1e-9
    two = abs(acos(1 / sqrt(2)) - acos(1 / 2) + acos(t)) < 1e-9
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
