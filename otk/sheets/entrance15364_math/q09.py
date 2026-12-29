"""ข้อ 9 — |A ∩ B| = 2 and |A ∪ B| = 6; 2⁶ subsets less the 2⁴ that keep to the 4 members outside A ∩ B.

``check`` lists the subsets."""
from itertools import combinations

PARAMS = {'power': 4, 'product': 12}
ANSWER = 48
VARIANTS = [{'power': 8, 'product': 15}, {'product': 10}]


def solve(power=4, product=12):
    both = power.bit_length() - 1
    union = product // both
    return 2 ** union - 2 ** (union - both)


def check(power=4, product=12):
    both = next(k for k in range(1, 20) if 2 ** k == power)
    union = range(next(u for u in range(1, 20) if u * both == product))
    return sum(any(m < both for m in s) for k in range(len(union) + 1) for s in combinations(union, k))
