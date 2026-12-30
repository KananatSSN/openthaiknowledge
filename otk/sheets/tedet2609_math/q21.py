"""ข้อ 21 — The order is 2, 1, 4, 5, 3.

``check`` tries all orders; p is the asked place 2."""
from itertools import permutations

PARAMS = {'p': 2}
ANSWER = 1
VARIANTS = [{'p': 4}]


def solve(p=2):
    order = [None] * 5
    order[4], order[3], order[2] = 3, 5, 4
    order[0], order[1] = 2, 1
    return order[p - 1]


def check(p=2):
    found = {t[p - 1] for t in permutations(range(1, 6)) if t.index(1) > t.index(2) and t[4] == 3 and set(t[min(t.index(3), t.index(4)) + 1:max(t.index(3), t.index(4))]) == {5}}
    return found.pop() if len(found) == 1 else None

