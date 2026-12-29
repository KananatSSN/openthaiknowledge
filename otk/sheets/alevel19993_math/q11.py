"""ข้อ 11 — One room gets two people: C(100, 2) pairs, then 99! arrangements, so 50·99·99!.

The answer is the factor of 99!. ``check`` counts by leaving rooms empty."""
from math import comb, factorial

PARAMS = {'people': 100}
ANSWER = 50 * 99
VARIANTS = [{'people': 4}, {'people': 7}, {'people': 60}]


def solve(people=100):
    return comb(people, 2)


def check(people=100):
    rooms = people - 1
    onto = sum((-1) ** k * comb(rooms, k) * (rooms - k) ** people for k in range(rooms + 1))
    whole, rest = divmod(onto, factorial(rooms))
    assert rest == 0
    return whole
