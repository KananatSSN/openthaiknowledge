"""ข้อ 34 — 272 patterns of family and role (counted on numbered chairs, over 8 turns) times 2⁴ for who is who: 544.

There are ``families`` families of two parents and ``kids`` children. ``solve`` counts the patterns; ``check`` lists all seatings."""
from fractions import Fraction
from itertools import permutations
from math import factorial

PARAMS = {'families': 2, 'kids': 2}
ANSWER = 544
VARIANTS = [{'kids': 1}, {'kids': 0}, {'families': 3, 'kids': 1}]


def solve(families, kids):
    n = families * (2 + kids)
    left = {(f, role): m for f in range(families) for role, m in (('P', 2), ('C', kids)) if m}
    row, count = [], 0

    def fits(i):
        return row[i][1] == 'P' or (row[i][0], 'P') in (row[i - 1], row[(i + 1) % n])

    def grow():
        nonlocal count
        if len(row) == n:
            count += fits(0) and fits(n - 1)
            return
        for seat in left:
            if left[seat]:
                left[seat] -= 1
                row.append(seat)
                if len(row) < 3 or fits(len(row) - 2):
                    grow()
                row.pop()
                left[seat] += 1
    grow()
    return Fraction(count * (2 * factorial(kids)) ** families, n)


def check(families, kids):
    size = 2 + kids
    n = families * size                                   # person p: family p // size, a parent if p % size < 2
    count = 0
    for rest in permutations(range(1, n)):
        r = (0, *rest)
        for i, p in enumerate(r):
            if p % size >= 2:
                a, b = r[i - 1], r[(i + 1) % n]
                if not (a // size == p // size and a % size < 2 or b // size == p // size and b % size < 2):
                    break
        else:
            count += 1
    return count
