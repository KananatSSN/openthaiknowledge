"""ข้อ 13 — 2, 4 and 8.

``check`` builds the number from the ones; x is the digit that is not used."""
from itertools import permutations

PARAMS = {'x': 1}
ANSWER = 842
VARIANTS = [{'x': 2}]


def solve(x=1):
    good = [100 * a + 10 * b + c for a, b, c in permutations([d for d in range(1, 10) if d != x], 3) if b % c == 0 and a % b == 0]
    assert len(good) == 1 or x != 1
    return max(good)


def check(x=1):
    good = []
    for c in range(1, 10):
        for b in range(2 * c, 10, c):
            for a in range(2 * b, 10, b):
                if x not in (a, b, c):
                    good.append(int(f'{a}{b}{c}'))
    return max(good)

