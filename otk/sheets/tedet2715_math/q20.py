"""ข้อ 20 — At B meet 1, 2 and 4; E = 36 needs 2 in front, so C = 1 · 4 · 5.

``check`` puts the pips on all six faces; e is the number at E."""
from itertools import permutations, product

PARAMS = {'e': 36}
ANSWER = 20
VARIANTS = [{'e': 15}]


def solve(e=36):
    found = set()
    for front, top, right in product(range(1, 7), repeat=3):
        if len({min(x, 7 - x) for x in (front, top, right)}) == 3 and front * top * right == 8 and front * (7 - top) * (7 - right) == e:
            found.add(top * right * (7 - front))
    return found.pop() if len(found) == 1 else None


def check(e=36):
    found = set()
    for top, bottom, front, back, left, right in permutations(range(1, 7)):
        if top + bottom == front + back == left + right == 7 and top * front * right == 8 and front * bottom * left == e:
            found.add(top * back * right)
    return found.pop() if len(found) == 1 else None

