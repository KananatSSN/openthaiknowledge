"""ข้อ 4 — the quantifiers turn over, xy < 0 stays, and x < 0 ∨ y < 0 is denied.

``check`` compares the statements over every rule on a universe of two."""
from itertools import product

PARAMS = {'deny': True}
ANSWER = '4'
VARIANTS = [{'deny': False}]


def solve(deny=True):
    return '4' if deny else '3'


def check(deny=True):
    # P(x, y): xy < 0; Q(x, y): x < 0 or y < 0, as free truth values
    left, U = {1, 2, 3, 4}, (0, 1)
    for p in product((True, False), repeat=4):
        for q in product((True, False), repeat=4):
            goal = any(all(not p[2 * x + y] or q[2 * x + y] for y in U) for x in U) != deny
            said = (all(any(not p[2 * x + y] or q[2 * x + y] for y in U) for x in U),
                    any(all(p[2 * x + y] and not q[2 * x + y] for y in U) for x in U),
                    any(all(not p[2 * x + y] or q[2 * x + y] for y in U) for x in U),
                    all(any(p[2 * x + y] and not q[2 * x + y] for y in U) for x in U))
            left &= {i for i, s in enumerate(said, 1) if s == goal}
    return ', '.join(map(str, sorted(left)))
