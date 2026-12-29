"""ข้อ 11 — ก the first part covers (0, 1) and the second x > 2; ข p → (q ∧ r) is (p → q) ∧ (p → r).

``check`` samples the universe and goes through the truth table."""
from itertools import product

PARAMS = {'start': 2, 'join': 'or'}
ANSWER = 'ก'
VARIANTS = [{'start': 1.5}, {'join': 'and'}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(start=2, join='or'):
    return _label(start >= 2, join == 'and')


def check(start=2, join='or'):
    xs = [k / 100 for k in range(1, 100)] + [start + k / 100 for k in range(1, 2000)]
    first = all((x - 0.5) ** 2 < 0.25 or (x - 1) ** 2 > 1 for x in xs)
    second = all((not p or (q and r)) == (((not p or q) or (not p or r)) if join == 'or' else ((not p or q) and (not p or r)))
                 for p, q, r in product((True, False), repeat=3))
    return _label(first, second)
