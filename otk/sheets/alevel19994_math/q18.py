"""ข้อ 18 — Person 3 takes 3, 6 or 9 and person 2 an even door: 12 pairs less the clash at 6; person 1 has 7 doors: 77.

``check`` tries every choice of three doors."""
from itertools import permutations

PARAMS = {'doors': 9}
ANSWER = 77
VARIANTS = [{'doors': 6}, {'doors': 12}, {'doors': 7}]


def solve(doors=9):
    return (doors // 3 * (doors // 2) - doors // 6) * (doors - 2)


def check(doors=9):
    return sum(b % 2 == 0 and c % 3 == 0 for a, b, c in permutations(range(1, doors + 1), 3))
