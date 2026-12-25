"""ข้อ 23 — ข sits down, ก opposite; two of the three women beside ข in 3 · 2 ways, the other four anywhere, 4! = 24: 144.

There are ``men`` and ``women`` friends, an even number in all. ``check`` lists every seating with ข fixed."""
from itertools import permutations
from math import factorial

PARAMS = {'men': 3, 'women': 3}
ANSWER = 144
VARIANTS = [{'men': 2, 'women': 2}, {'men': 1}, {'men': 2, 'women': 4}]


def solve(men, women):
    return women * (women - 1) * factorial(men + women - 2)


def check(men, women):
    people = ['ก'] + [f'm{i}' for i in range(men)] + [f'w{i}' for i in range(women)]
    n = len(people) + 1
    return sum(p[n // 2 - 1] == 'ก' and p[0][0] == p[-1][0] == 'w' for p in permutations(people))
