"""ข้อ 30 — A = 4, the hexagon 1, B = 5, the heart 3 and the cross 6.

``check`` starts with the lower bar; p and d are the distances of the lower bar and of B."""
from itertools import permutations

PARAMS = {'p': 4, 'd': 3}
ANSWER = 45
VARIANTS = [{'p': 7, 'd': 1}]


def solve(p=4, d=3):
    good = {10 * a + b for a, x, b, h, c in permutations((1, 3, 4, 5, 6)) if 3 * 2 + 2 * h == 2 * c and 6 * a + 5 * x + d * b == p * (2 + h + c)}
    assert len(good) == 1
    return good.pop()


def check(p=4, d=3):
    found = []
    for h in range(1, 7):
        c = h + 3
        if c not in range(1, 7) or 2 in (h, c):
            continue
        left = [x for x in range(1, 7) if x not in (2, h, c)]
        for a in left:
            for b in left:
                x = sum(left) - a - b
                if a != b and 6 * a + 5 * x + d * b == p * (2 + h + c):
                    found.append(10 * a + b)
    return found[0] if len(found) == 1 else None
