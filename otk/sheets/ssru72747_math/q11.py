"""ข้อ 11.1 — b = 1 ∗ 4 = 4 ∗ 1 = 1 and c = 3 ∗ 1 = 1 ∗ 3 = 2 (commutativity); a = 1 ∗ 1 = 1 ∗ (2 ∗ 2) = (1 ∗ 2) ∗ 2 = 3 ∗ 2 = 4 (associativity).

The answer is (a, b, c). ``solve`` deduces them (``_cayley.deduce``); ``check`` tries every commutative, associative completion.
"""

from ._cayley import LABELS, deduce, search

PARAMS = {"labels": LABELS}
ANSWER = (4, 1, 2)
VARIANTS = [{"labels": (1, 2, 3, 4)}, {"labels": (4, 3, 1, 2)}, {"labels": (2, 4, 3, 1)}]


def solve(labels=LABELS):
    return deduce(labels)


def check(labels=LABELS):
    return search(labels)
