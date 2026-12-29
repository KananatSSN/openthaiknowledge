"""ข้อ 1 — A − B = ∅ means A ⊂ B, so A ∪ B = B. The other four fail for some A and B.

``if_`` is the "if" part. The answer lists the conclusions that always follow.
``check`` goes through the subsets of a three-member set."""
from itertools import product

PARAMS = {'if_': 'A − B'}
ANSWER = 'B = A ∪ B'
VARIANTS = [{'if_': 'A ∩ B'}, {'if_': 'B − A'}]


def solve(if_='A − B'):
    # which of "A only", "both", "B only" may hold members once the condition is given
    a_only, both, b_only = {'A − B': (0, 1, 1), 'A ∩ B': (1, 0, 1), 'B − A': (1, 1, 0)}[if_]
    ends = {'B = A ∪ B': not a_only, 'B = A ∩ B': not b_only, 'B = A − B': not (a_only or both or b_only)}
    return ', '.join(e for e, t in ends.items() if t) or 'ไม่มี'


def check(if_='A − B'):
    subsets = [frozenset(i for i in range(3) if m >> i & 1) for m in range(8)]
    ops = {'A ∪ B': lambda a, b: a | b, 'A ∩ B': lambda a, b: a & b,
           'A − B': lambda a, b: a - b, 'B − A': lambda a, b: b - a}
    pairs = [(a, b) for a, b in product(subsets, repeat=2) if not ops[if_](a, b)]
    return ', '.join(f'B = {o}' for o in ('A ∪ B', 'A ∩ B', 'A − B')
                     if all(b == ops[o](a, b) for a, b in pairs)) or 'ไม่มี'
