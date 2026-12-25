"""ข้อ 44 — of the 24 numbers only 7436 and 3476 are multiples of 44: 22 are not.

``digits`` are the four digits. ``solve`` uses the tests for 4 and 11; ``check`` divides."""
from itertools import permutations

PARAMS = {'digits': (3, 4, 6, 7)}
ANSWER = 22
VARIANTS = [{'digits': (1, 2, 3, 4)}, {'digits': (2, 4, 5, 7)}, {'digits': (3, 5, 6, 8)}]


def solve(digits):
    good = 0
    for a, b, c, d in permutations(digits):
        good += (2 * c + d) % 4 == 0 and (a + c - b - d) % 11 == 0
    return 24 - good


def check(digits):
    want = sorted(map(str, digits))
    return sum(n % 44 != 0 and sorted(str(n)) == want for n in range(1000, 10000))
