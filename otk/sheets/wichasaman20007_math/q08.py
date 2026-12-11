"""ข้อ 8 — tie the two 3s into one block: six distinct objects, 6! = 720 numbers (the block itself has one order).

``digits`` contain exactly two 3s. ``check`` lists every distinct arrangement and keeps those with "33"."""
import itertools
import math
from collections import Counter

PARAMS = {'digits': (1, 2, 3, 3, 4, 5, 6)}
ANSWER = 720
VARIANTS = [{'digits': (1, 2, 3, 3)}, {'digits': (1, 2, 3, 3, 4)}, {'digits': (1, 1, 2, 3, 3)}]


def solve(digits=(1, 2, 3, 3, 4, 5, 6)):
    others = list(digits)
    others.remove(3)
    others.remove(3)
    out = math.factorial(len(others) + 1)
    for v in Counter(others).values():
        out //= math.factorial(v)
    return out


def check(digits=(1, 2, 3, 3, 4, 5, 6)):
    words = {''.join(map(str, p)) for p in itertools.permutations(digits)}
    return sum(1 for w in words if '33' in w)
