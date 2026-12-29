"""ข้อ 3 — Some x is in A and outside B ∪ C, that is outside both.

``check`` compares the options for all subsets of a 3-element set."""
from itertools import combinations, product

PARAMS = {'op': 'union'}                        # A ⊄ B ∪ C, or B ∩ C
ANSWER = '2'
VARIANTS = [{'op': 'intersection'}]


def solve(op='union'):
    return '2' if op == 'union' else 'ไม่มี'


def check(op='union'):
    U = range(3)
    S = [set(c) for k in range(4) for c in combinations(U, k)]
    opts = (lambda a, b, c: all(x not in a or (x not in b and x not in c) for x in U),
            lambda a, b, c: any(x in a and x not in b and x not in c for x in U),
            lambda a, b, c: all(x in a and (x not in b or x not in c) for x in U),
            lambda a, b, c: any(x not in a or (x not in b and x not in c) for x in U))
    return ', '.join(str(i) for i, o in enumerate(opts, 1)
                     if all(o(a, b, c) == (not a <= (b | c if op == 'union' else b & c)) for a, b, c in product(S, repeat=3))) or 'ไม่มี'
