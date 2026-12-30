"""ข้อ 28 — The sevenths are 2 and 6 or 3 and 5, and the whole numbers differ by 2.

``check`` compares sevenths; k is the numerator of the result."""
from itertools import permutations

PARAMS = {'k': 1}
ANSWER = 6
VARIANTS = [{'k': 2}]


def solve(k=1):
    return sum(7 + a + 7 * b + c == 7 * d + k for a, b, c, d in permutations(range(2, 7), 4))


def check(k=1):
    count = 0
    for a in range(2, 7):
        for c in {2, 3, 4, 5, 6} - {a}:
            carry, rest = divmod(a + c, 7)
            if rest == k:
                left = {2, 3, 4, 5, 6} - {a, c}
                count += sum(b + 1 + carry in left for b in left)
    return count

