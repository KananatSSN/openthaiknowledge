"""ข้อ 20 — Number 2 drinks orange and number 3 not apple, so number 1 drinks apple and wears the cat.

``check`` tries all masks and drinks; m is the mask of the thief."""
from itertools import permutations

PARAMS = {'m': 'cat'}
ANSWER = 1
VARIANTS = [{'m': 'lion'}]


def solve(m='cat'):
    drink = {2: 'orange', 1: 'apple', 3: 'grape'}
    mask = {'apple': 'cat', 'orange': 'lion', 'grape': 'rabbit'}
    return next(k for k, d in drink.items() if mask[d] == m)


def check(m='cat'):
    out = set()
    for mask in permutations(('cat', 'rabbit', 'lion')):
        for drink in permutations(('orange', 'apple', 'grape')):
            by = dict(zip(mask, drink))
            if by['rabbit'] != 'orange' and by['cat'] == 'apple' and drink[2] != 'apple' and drink[1] == 'orange':
                out.add(mask.index(m) + 1)
    return out.pop() if len(out) == 1 else None

