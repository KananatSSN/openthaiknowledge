"""ข้อ 2 — A − (B ∩ C) = (A − B) ∪ (A − C) always, so option 1 holds; the others fail for some sets.

``op`` is the operation in B ∩ C. The answer lists the options that always hold.
``check`` puts one member in each region of the diagram."""
from itertools import product

PARAMS = {'op': '∩'}
ANSWER = '1'
VARIANTS = [{'op': '∪'}]


def solve(op='∩'):
    # an inclusion that holds for one member in any region holds for all sets
    def always(f):
        return all(f(a, b, c) for a, b, c in product((True, False), repeat=3))
    inner = (lambda b, c: b and c) if op == '∩' else (lambda b, c: b or c)
    options = (always(lambda a, b, c: not (a and not inner(b, c)) or (a and not b) or (a and not c)),
               always(lambda a, b, c: not (a and not b and c) or inner(b, c)),
               False,                            # equal when C is empty
               always(lambda a, b, c: not ((a and b) or c) or a or b),
               always(lambda a, b, c: not (a and not b and c and not b)))
    return ', '.join(str(i) for i, t in enumerate(options, 1) if t)


def check(op='∩'):
    subsets = [frozenset(i for i in range(3) if m >> i & 1) for m in range(8)]
    left = {1, 2, 3, 4, 5}
    for A, B, C in product(subsets, repeat=3):
        inner = B & C if op == '∩' else B | C
        holds = (A - inner <= (A - B) | (A - C), (A - B) & C <= inner, (A | B) - C != A | B,
                 (A & B) | C <= A | B, not (A - B) & (C - B))
        left -= {i for i, t in enumerate(holds, 1) if not t}
    return ', '.join(map(str, sorted(left)))
