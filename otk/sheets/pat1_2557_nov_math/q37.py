"""ข้อ 37 — choose the 2 common members, then each of the other 3 is in A only, in B only or in neither: C(5, 2)·3³ = 270.

𝒰 has n members and A ∩ B has k. ``check`` lists all pairs of subsets."""
from math import comb

PARAMS = {'n': 5, 'k': 2}
ANSWER = 270
VARIANTS = [{'n': 4}, {'k': 1}, {'n': 6, 'k': 3}]


def solve(n, k):
    return comb(n, k) * 3 ** (n - k)


def check(n, k):
    return sum(bin(a & b).count('1') == k for a in range(2 ** n) for b in range(2 ** n))
