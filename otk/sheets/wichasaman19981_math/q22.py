"""ข้อ 22 — Shelves hold 8, 5 + 3 and 4 + 4: 3! shelf orders, 2!·2! block orders, and 8!5!4!4!3! inside the blocks.

That is option 4, 4(3!)²(4!)²5!8!. In the variants the blocks also fill the three shelves in one way.
``check`` tries every assignment of the five types to shelves."""
import math
from itertools import product

PARAMS = {'sizes': (8, 5, 4, 4, 3), 'cap': 8}
ANSWER = 4 * 6 ** 2 * 24 ** 2 * 120 * 40320
VARIANTS = [{'sizes': (8, 6, 2, 5, 3)}, {'sizes': (7, 4, 3, 5, 2), 'cap': 7}, {'sizes': (3, 3, 4, 2, 6), 'cap': 6}]


def solve(sizes=(8, 5, 4, 4, 3), cap=8):
    assert max(sizes) == cap and sum(sizes) == 3 * cap
    return 6 * 2 * 2 * math.prod(map(math.factorial, sizes))


def check(sizes=(8, 5, 4, 4, 3), cap=8):
    layouts = 0
    for where in product(range(3), repeat=len(sizes)):
        shelves = [[s for s, w in zip(sizes, where) if w == k] for k in range(3)]
        if all(sum(s) == cap for s in shelves):
            layouts += math.prod(math.factorial(len(s)) for s in shelves)
    for s in sizes:
        for i in range(2, s + 1):
            layouts *= i
    return layouts
