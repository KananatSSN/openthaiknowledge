"""ข้อ 10 — of 600 boxes 100 are A′B, 100 are AB′ and 400 AB; one of each rare kind: 100·100/C(600, 2) = 100/1797, so 1897.

The two boxes are drawn without putting the first back, as in the key; independent boxes would give 1/18. ``common`` and ``rare`` are the
500 and 100. ``check`` lists the pairs of boxes."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'common': 500, 'rare': 100}
ANSWER = 1897
VARIANTS = [{'common': 50, 'rare': 10}, {'common': 90, 'rare': 30}, {'common': 200, 'rare': 1}]


def solve(common, rare):
    p = Fraction(rare * rare, comb(common + rare, 2))
    return p.numerator + p.denominator


def check(common, rare):
    first = ['A'] * common + ['a'] * rare
    second = ['b'] * rare + ['B'] * common                # the rare ones never meet
    boxes = [{'A': 1, 'a': 2}[x] | {'B': 4, 'b': 8}[y] for x, y in zip(first, second)]
    assert 10 not in boxes
    good = sum(x | y == 15 for x, y in combinations(boxes, 2))
    p = Fraction(good, len(boxes) * (len(boxes) - 1) // 2)
    return p.numerator + p.denominator
