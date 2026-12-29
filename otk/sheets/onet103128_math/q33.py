"""ข้อ 33 — AVATAR has 6 letters with three A: 6!/3! = 120.

``check`` lists the different orders."""
from collections import Counter
from itertools import permutations
from math import factorial, prod

PARAMS = {'word': 'AVATAR'}
ANSWER = 120
VARIANTS = [{'word': 'BANANA'}, {'word': 'LEVEL'}]


def solve(word='AVATAR'):
    return factorial(len(word)) // prod(factorial(n) for n in Counter(word).values())


def check(word='AVATAR'):
    return len(set(permutations(word)))
