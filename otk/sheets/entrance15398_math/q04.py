"""ข้อ 4 — 1 needs ∧ in place of →, 2 needs ∀x∃y, 3 needs ∀x∀y; 4 is written as it is said.

``check`` tries every meaning of the conditions on a 2-element universe."""
from itertools import product

PARAMS = {'joint': 'imp'}                       # the sign inside statement 1: → or ∧
ANSWER = '4'
VARIANTS = [{'joint': 'and'}]


def solve(joint='imp'):
    return '4' if joint == 'imp' else '1, 4'


def check(joint='imp'):
    U, B = (0, 1), (True, False)
    one = all(any(p[x] and q[x] for x in U) == any((not p[x] or q[x]) if joint == 'imp' else (p[x] and q[x]) for x in U)
              for p in product(B, repeat=2) for q in product(B, repeat=2))
    R = [{(x, y): v[2 * x + y] for x in U for y in U} for v in product(B, repeat=4)]
    two = all(all(any(r[x, y] for y in U) for x in U) == any(all(r[x, y] for x in U) for y in U) for r in R)
    three = all(all(r[x, y] for x in U for y in U) == any(r[x, y] for x in U for y in U) for r in R)
    four = all((not all(p) or not all(not n[y] or not q[y] for y in U)) == (not all(p) or any(n[y] and q[y] for y in U))
               for p in product(B, repeat=2) for q in product(B, repeat=2) for n in product(B, repeat=2))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
