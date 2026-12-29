"""ข้อ 9 — 9 is in A ∪ B but not A ∪ C, so it is in B only; 8 is in A ∩ B but not A ∩ C; 6 and 4 cannot be in B − C.

``check`` tries every choice of A, B and C."""
from itertools import product

PARAMS = {'ab': (6, 8), 'aub': (4, 6, 7, 8, 9), 'ac': (6, 7), 'auc': (4, 5, 6, 7, 8)}
ANSWER = '8, 9'
VARIANTS = [{'ac': (6, 8, 7)}, {'ab': (6,), 'aub': (4, 6, 7, 9), 'auc': (4, 5, 6, 7)}]


def solve(ab=(6, 8), aub=(4, 6, 7, 8, 9), ac=(6, 7), auc=(4, 5, 6, 7, 8)):
    out = (set(ab) - set(ac)) | (set(aub) - set(auc))
    return ', '.join(map(str, sorted(out)))


def check(ab=(6, 8), aub=(4, 6, 7, 8, 9), ac=(6, 7), auc=(4, 5, 6, 7, 8)):
    out = []
    for x in sorted({*ab, *aub, *ac, *auc}):
        fits = {b and not c for a, b, c in product((True, False), repeat=3)
                if (a and b) == (x in ab) and (a or b) == (x in aub) and (a and c) == (x in ac) and (a or c) == (x in auc)}
        assert len(fits) == 1
        out += [x] * fits.pop()
    return ', '.join(map(str, out))
