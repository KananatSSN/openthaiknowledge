"""ข้อ 11.4 — 2¹ = 2, 2² = 1, 2³ = 3, 2⁴ = 4 = e: ∘(2) = 4.

``solve`` uses the exponent k of 2 in the cyclic labelling: 4/gcd(k, 4); ``check`` multiplies until e.
"""

from math import gcd

from ._cayley import LABELS, table

PARAMS = {"labels": LABELS}
ANSWER = 4
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (4, 3, 1, 2)}, {"labels": (2, 4, 3, 1)}]


def solve(labels=LABELS):
    return 4 // gcd(labels.index(2), 4)


def check(labels=LABELS):
    t, e = table(labels), labels[0]
    k, x = 1, 2
    while x != e:
        x, k = t[(x, 2)], k + 1
    return k
