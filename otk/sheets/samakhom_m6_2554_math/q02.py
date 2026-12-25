"""ข้อ 2 — the parts of A∩B outside C and of A∩C outside B are empty, so A − B and A − C are both the part of A alone.

``empty`` names the empty regions: '110' is in A and B but not in C. The answer lists the choices that always hold. ``check`` builds the
sets with every choice of the other regions."""
from itertools import combinations, product

PARAMS = {'empty': ('110', '101')}
ANSWER = (2,)
VARIANTS = [{'empty': ('110', '011')}, {'empty': ('011',)}, {'empty': ('110', '101', '111')}]


def solve(empty):
    needs = ({'011'}, {'110', '101'}, {'110', '101', '111'}, {'110', '011'})
    return tuple(i for i, need in enumerate(needs, 1) if need <= set(empty))


def check(empty):
    free = [''.join(r) for r in product('01', repeat=3) if ''.join(r) not in empty]
    good = [True] * 4
    for n in range(len(free) + 1):
        for U in combinations(free, n):
            A, B, C = ({x for x in U if x[k] == '1'} for k in range(3))
            for i, v in enumerate((B & C <= A, A - B == A - C, not (B | C) & A, B - C == B - A)):
                good[i] &= v
    return tuple(i for i, g in enumerate(good, 1) if g)
