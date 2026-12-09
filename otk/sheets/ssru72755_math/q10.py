"""ข้อ 1.10 — Z₃[x]/⟨x² + 1⟩ has 3² = 9 elements (remainders a + bx).

The answer is the count. ``check`` reduces every polynomial of degree ≤ 3 modulo x² + 1 and counts the distinct remainders.
"""

from itertools import product

PARAMS = {"p": 3}
ANSWER = 9
VARIANTS = [{"p": 2}, {"p": 5}, {"p": 7}]


def solve(p=3):
    return p * p


def check(p=3):
    rems = set()
    for c in product(range(p), repeat=4):
        a = [*c]
        for k in (3, 2):                                     # x^k = −x^{k−2}
            a[k - 2] = (a[k - 2] - a[k]) % p
            a[k] = 0
        rems.add((a[0], a[1]))
    return len(rems)
