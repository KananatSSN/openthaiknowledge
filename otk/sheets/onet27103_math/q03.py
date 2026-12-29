"""ข้อ 3 — มานี works hard, fails and is the head of the class, so "head ↔ not passing" is the true one.

``second`` is the truth value of the second statement. The answer lists the true options by number.
``check`` lists the cases that fit."""
from itertools import product

PARAMS = {'second': True}
ANSWER = '5'
VARIANTS = [{'second': False}]


def solve(second=True):
    works, passes, head = True, False, second
    options = (not works or passes, passes and not head, works == passes, not head or not works, head != passes)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if t)


def check(second=True):
    rows = [(w, p, h) for w, p, h in product((0, 1), repeat=3) if w > p and max(h, p) == second]
    options = (lambda w, p, h: w <= p, lambda w, p, h: p > h, lambda w, p, h: w == p, lambda w, p, h: h + w < 2,
               lambda w, p, h: h == 1 - p)
    return ', '.join(str(i) for i, f in enumerate(options, 1) if all(f(*r) for r in rows))
