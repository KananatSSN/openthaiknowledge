"""ข้อ 15 — 100 − 5 = 95, so 1, 0 and 9.

``check`` tries all digits; e is the 5 taken away."""
from itertools import permutations

PARAMS = {'e': 5}
ANSWER = 109
VARIANTS = [{'e': 15}]


def solve(e=5):
    a, b, c = 1, 0, (100 - e) // 10
    assert (a, b) == (1, 0)
    return min(100 * a + 10 * b + c, 100 * a + 10 * c + b)


def check(e=5):
    found = set()
    for x, y, z in permutations(range(10), 3):
        if x and 100 * x + 11 * y - e == 10 * z + -e % 10:
            found.add(min(int(''.join(map(str, p))) for p in permutations((x, y, z)) if p[0]))
    return found.pop() if len(found) == 1 else None

