"""ข้อ 30 — a₃ is carried from place 3 to place 6 when it is the largest of the first six and a₇ is larger still: 10!/(7 · 6) = 86400.

``check`` runs the method on all orders of 8 numbers and scales up; n is the 10."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 10}
ANSWER = 86400
VARIANTS = [{'n': 9}]


def solve(n=10):
    return factorial(n) // 42


def check(n=10):
    small = 8
    count = 0
    for p in permutations(range(small)):
        a = list(p)
        for i in range(small - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
        count += a[5] == p[2]
    # numbers after place 8 do not matter for places up to 6
    return count * factorial(n) // factorial(small)
