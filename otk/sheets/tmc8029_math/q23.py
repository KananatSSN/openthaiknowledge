"""ข้อ 23 — The four sides together count the corners twice: 4S = 136 + (I + T + M + C), so the sum of the corners is divisible by 4 and at least
10: 12 is reached with S = 37.

``check`` searches for a filling; first is the smallest number."""
from itertools import combinations, permutations

PARAMS = {'first': 1}
ANSWER = 12
VARIANTS = [{'first': 2}]


def solve(first=1):
    total, least = sum(range(first, first + 16)), sum(range(first, first + 4))
    while (total + least) % 4:
        least += 1
    return least


def check(first=1):
    numbers = range(first, first + 16)

    def fill(needs, left):
        if not needs:
            return True
        return any(fill(needs[1:], left - set(c)) for c in combinations(sorted(left), 3) if sum(c) == needs[0])
    for corners in sorted(combinations(numbers, 4), key=sum):
        side = (sum(numbers) + sum(corners)) / 4
        if side == int(side):
            for i, t, m, c in permutations(corners):
                if fill([side - i - t, side - t - m, side - m - c, side - c - i], set(numbers) - set(corners)):
                    return sum(corners)

