"""ข้อ 12 — the false statement about sets is number 3: (A ∪ B) − A = B − A, which is B only when A ∩ B = ∅.

``disjoint`` adds that condition. The answer lists the statements that are not always true. ``check`` tries all
subsets of a set of four."""
from itertools import product

PARAMS = {'disjoint': False}
ANSWER = '3'
VARIANTS = [{'disjoint': True}]


def solve(disjoint=False):
    kinds = [(a, b) for a, b in product((0, 1), repeat=2) if not (disjoint and a and b)]

    def always(f):
        return all(f(a, b) for a, b in kinds)

    truth = [not always(lambda a, b: not (a and b)) or always(lambda a, b: b <= 1 - a and a <= 1 - b),
             always(lambda a, b: (a and not (a and b)) == (a and not b)),
             always(lambda a, b: bool((a or b) and not a) == bool(b)),
             True]                      # A ∩ B = A means that every member of A is in B
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t) or 'ไม่มี'


def check(disjoint=False):
    U = set(range(4))
    subsets = [{x for x in U if k >> x & 1} for k in range(16)]
    false = set()
    for A, B in product(subsets, repeat=2):
        if disjoint and A & B:
            continue
        if not A & B and not (A <= U - B and B <= U - A):
            false.add(1)
        if A - (A & B) != A - B:
            false.add(2)
        if (A | B) - A != B:
            false.add(3)
        if A & B == A and not A <= B:
            false.add(4)
    return ', '.join(map(str, sorted(false))) or 'ไม่มี'
