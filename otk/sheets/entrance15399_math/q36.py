"""ข้อ 36 — In M M W W M M W W … each man has a woman on one side only; the husband is the left or the right man of his pair: 2·5!·5!.

``check`` lists the women's seatings for both patterns."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 6}
ANSWER = 28800
VARIANTS = [{'n': 4}]


def solve(n=6):
    return 2 * factorial(n - 1) ** 2


def check(n=6):
    count = 0
    for shift in (0, 1):                        # the husband is in seat 0
        seats = [k for k in range(2 * n) if (k + shift) % 4 in (2, 3)]
        for women in permutations(seats):       # women[0] is the wife's seat
            if women[0] in (1, 2 * n - 1):
                count += factorial(n - 1)
    return count
