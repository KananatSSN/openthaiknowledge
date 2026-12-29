"""ข้อ 13 — 1 divides both 1 and 99, so "divides" pairs 1 with two numbers and is not a function.

The answer lists the relations that are not functions by option number. ``check`` counts pairs with the same first member."""
from collections import Counter

PARAMS = {'members': (1, 99)}
ANSWER = '3'
VARIANTS = [{'members': (2, 3)}, {'members': (1, 3, 9)}]


def solve(members=(1, 99)):
    out = []
    tests = (lambda x, y: x == y, lambda x, y: x != y, lambda x, y: y % x == 0, lambda x, y: y % x != 0)
    for i, t in enumerate(tests, 1):
        if any(sum(1 for y in members if t(x, y)) > 1 for x in members):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'


def check(members=(1, 99)):
    every = [(x, y) for x in members for y in members]
    divides = {(x, y) for x, y in every if y // x * x == y}
    same = {(x, x) for x in members}
    relations = (same, set(every) - same, divides, set(every) - divides)
    return ', '.join(str(i) for i, r in enumerate(relations, 1)
                     if max(Counter(x for x, _ in r).values(), default=0) > 1) or 'ไม่มี'
