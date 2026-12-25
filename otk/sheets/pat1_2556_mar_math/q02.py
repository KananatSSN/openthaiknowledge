"""ข้อ 2 — ก: A ∩ B lies inside A ∪ B ∪ C, so the left is A − (A ∩ B) = A − B. ข: both sets are A ∩ B′ ∩ C′. Both are right.

``inner`` is the set intersected with A ∩ B in ก, and ``right`` the set on the right of ข. ``check`` goes through all subsets."""
from itertools import product

PARAMS = {'inner': 'A∪B∪C', 'right': '(A−B)−C'}
ANSWER = 'กข'
VARIANTS = [{'inner': 'C'}, {'right': 'A−(B−C)'}, {'inner': 'C', 'right': 'A−(B∩C)'}]


def solve(inner, right):
    # membership of one element decides both identities
    first = second = True
    for a, b, c in product((False, True), repeat=3):
        box = {'A∪B∪C': a or b or c, 'C': c}[inner]
        first &= (a and not (a and b and box)) == (a and not b)
        other = {'(A−B)−C': (a and not b) and not c, 'A−(B−C)': a and not (b and not c), 'A−(B∩C)': a and not (b and c)}[right]
        second &= (a and not (b or c)) == other
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'


def check(inner, right):
    U = frozenset(range(4))
    sets = [frozenset(i for i in U if k >> i & 1) for k in range(16)]
    power = lambda s: {x for x in sets if x <= s}
    first = second = True
    for A, B, C in product(sets, repeat=3):
        box = A | B | C if inner == 'A∪B∪C' else C
        first &= A - ((A & B) & box) == A - B
        other = (A - B) - C if right == '(A−B)−C' else A - (B - C) if right == 'A−(B−C)' else A - (B & C)
        second &= power(A - (B | C)) == power(other)
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
