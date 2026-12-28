"""ข้อ 20 — Five non-adjacent chairs out of 11 can be chosen in C(7, 5) ways, times 5!, which is 7!/2! = 2520.

``check`` lists the chair choices."""
import math
from itertools import combinations

PARAMS = {'chairs': 11, 'people': 5}
ANSWER = math.factorial(7) // math.factorial(2)
VARIANTS = [{'people': 4}, {'chairs': 9}, {'chairs': 13, 'people': 6}]


def solve(chairs=11, people=5):
    return math.perm(chairs - people + 1, people)


def check(chairs=11, people=5):
    seats = [s for s in combinations(range(chairs), people)
             if all(b - a > 1 for a, b in zip(s, s[1:]))]
    return len(seats) * math.factorial(people)
