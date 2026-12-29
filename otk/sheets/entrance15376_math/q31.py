"""ข้อ 31 — choose the 8 people, then share the tickets out: C(10, 8) · 8!/(2! 3! 3!).

``check`` picks the people for each class in turn."""
from math import comb, factorial, prod

PARAMS = {'people': 10, 'tickets': (2, 3, 3)}
ANSWER = 25200
VARIANTS = [{'people': 9}, {'tickets': (2, 2, 4)}]


def solve(people=10, tickets=(2, 3, 3)):
    n = sum(tickets)
    return comb(people, n) * factorial(n) // prod(factorial(t) for t in tickets)


def check(people=10, tickets=(2, 3, 3)):
    ways, left = 1, people
    for t in tickets:
        ways *= comb(left, t)
        left -= t
    return ways
