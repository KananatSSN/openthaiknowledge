"""ข้อ 31 — D = {1, e} and E = {e}, both inside A ∩ B. |A| = 3, |B| = 5, |A ∩ C| = 1, |C − A| = 2. 2 is in A but not B, so
A ∩ B = D and |A ∪ B| = 6; C adds the 2 members outside A, none of them in B: 8.

The parameters are the sizes of P(B) and P(C − A); P(A) has 8 and P(A ∩ C) has 2. ``check`` tries every way to fill the
regions of the diagram."""
from itertools import product

PARAMS = {'pb': 32, 'pca': 4}
ANSWER = 8
VARIANTS = [{'pb': 64}, {'pca': 16}, {'pb': 128, 'pca': 2}]


def solve(pb, pca):
    b, extra = pb.bit_length() - 1, pca.bit_length() - 1
    return 3 + b - 2 + extra


def check(pb, pca):
    totals = set()
    # B ∩ C = ∅ leaves the regions: A only, B only, A ∩ B, A ∩ C, C only
    for a, b, ab, ac, c in product(range(9), repeat=5):
        if (2 ** (a + ab + ac), 2 ** (b + ab), 2 ** ac, 2 ** c) == (8, pb, 2, pca) and ab >= 2 and a + ac >= 1:
            if a + b + ab + ac >= 5:                     # 1, 2, 3, 4, 5 are all in A ∪ B
                totals.add(a + b + ab + ac + c)
    return totals.pop() if len(totals) == 1 else None
