"""ข้อ 7 — Bum, Lek, Min, Jib from heavy to light. The answer is the option number.

``check`` tries all orders; w lists the pairs heavier–lighter and o the options."""
from itertools import permutations

PARAMS = {'w': ('LM', 'MJ', 'BL'), 'o': ('JL', 'LB', 'JM', 'MB', 'JB')}
ANSWER = 5
VARIANTS = [{'w': ('LM', 'MJ', 'JB'), 'o': ('JL', 'LB', 'JM', 'MB', 'JB')}]


def solve(w=('LM', 'MJ', 'BL'), o=('JL', 'LB', 'JM', 'MB', 'JB')):
    heavy, light = {a for a, _ in w}, {b for _, b in w}
    pair = (heavy - light) | (light - heavy)
    return next(k for k, t in enumerate(o, 1) if set(t) == pair)


def check(w=('LM', 'MJ', 'BL'), o=('JL', 'LB', 'JM', 'MB', 'JB')):
    found = {frozenset((p[0], p[-1])) for p in permutations('BLMJ') if all(p.index(a) < p.index(b) for a, b in w)}
    ends = found.pop()
    return next(k for k, t in enumerate(o, 1) if frozenset(t) == ends) if not found else None

