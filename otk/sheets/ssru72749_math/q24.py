"""ข้อ 21.4 — 1¹ = 1, 1² = 3, 1³ = 4, 1⁴ = 2 = e: ∘(1) = 4.

``solve`` uses the exponent k of 1 in the cyclic labelling: 4/gcd(k, 4); ``check`` multiplies until e.
"""

from math import gcd

from ._cayley import LABELS, table

PARAMS = {"labels": LABELS}
ANSWER = 4
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (4, 3, 1, 2)}, {"labels": (3, 4, 2, 1)}]


def solve(labels=LABELS):
    return 4 // gcd(labels.index(1), 4)


def check(labels=LABELS):
    t, e = table(labels), labels[0]
    k, x = 1, 1
    while x != e:
        x, k = t[(x, 1)], k + 1
    return k
