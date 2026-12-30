"""ข้อ 9 — The back place is 3 high, in the middle row the places are 1, 1, 2 and the front place 1: 8 cubes.

``check`` tries all heights; tall is the height at the back."""
from itertools import product

PARAMS = {'tall': 3}
ANSWER = 8
VARIANTS = [{'tall': 4}]


def solve(tall=3):
    return tall + 1 + 1 + 2 + 1


def check(tall=3):
    found = set()
    for a, b, c, d, e in product(range(1, tall + 1), repeat=5):  # back; middle row; front
        if (max(b, e), c, max(a, d)) == (1, 1, tall) and (e, max(b, c, d), a) == (1, 2, tall):
            found.add(a + b + c + d + e)
    return found.pop() if len(found) == 1 else tuple(sorted(found))

