"""ข้อ 11.1 — b = 3 ∗ 1 = 1 ∗ 3 = 1 (commutativity); a = 2 ∗ 2 = 2 ∗ (1 ∗ 1) = (2 ∗ 1) ∗ 1 = 4 ∗ 1 = 3 (associativity).

The answer is (a, b). ``solve`` deduces them as above (``_cayley.deduce``); ``check`` tries every completion that is commutative
and associative.
"""

from ._cayley import LABELS, deduce, search

PARAMS = {"labels": LABELS}
ANSWER = (3, 1)
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (2, 4, 1, 3)}, {"labels": (4, 3, 1, 2)}]


def solve(labels=LABELS):
    return deduce(labels)


def check(labels=LABELS):
    return search(labels)
