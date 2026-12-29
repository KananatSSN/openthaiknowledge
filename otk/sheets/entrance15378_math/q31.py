"""ข้อ 31 — Thai stamps must take places 1, 3, 5, 7: C(5, 4)·4! ways, and the foreign ones C(4, 3)·3!.

``check`` counts place by place."""
from math import comb, factorial

PARAMS = {'thai': 5, 'other': 4}
ANSWER = 2880
VARIANTS = [{'thai': 4}, {'other': 5}]


def solve(thai=5, other=4):
    return comb(thai, 4) * factorial(4) * comb(other, 3) * factorial(3)


def check(thai=5, other=4):
    def fill(place, left):
        if place == 7:
            return 1
        kind = place % 2
        rest = list(left)
        rest[kind] -= 1
        return left[kind] * fill(place + 1, rest) if left[kind] else 0
    return fill(0, [thai, other])
