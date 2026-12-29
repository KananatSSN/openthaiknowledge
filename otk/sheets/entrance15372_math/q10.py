"""ข้อ 10 — (1) the first premise is p, so q; (2) ~s gives ~r, and ~r gives p.

``check`` searches the truth tables."""
from itertools import product

PARAMS = {'join': 'and'}                        # p ∨ (p ∧ ~q) or p ∨ (p ∨ ~q)
ANSWER = '(1), (2)'
VARIANTS = [{'join': 'or'}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(join='and'):
    return _label(join == 'and', True)


def check(join='and'):
    one = all(q for p, q in product((True, False), repeat=2)
              if (p or ((p and not q) if join == 'and' else (p or not q))) and (not p or q))
    two = all(p for p, r, s in product((True, False), repeat=3) if (p or r) and (not r or s) and not s)
    return _label(one, two)
