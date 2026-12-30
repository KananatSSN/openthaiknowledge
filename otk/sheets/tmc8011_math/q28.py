"""ข้อ 28 — f is a permutation with f(4), f(8) in {3, 6, 9}: 3 · 2 · 7! = 30240.

``check`` counts permutations of smaller sets by listing and the full case by choosing images step by step; n is the 9."""
from math import factorial

PARAMS = {'n': 9}
ANSWER = 30240
VARIANTS = [{'n': 8}]


def solve(n=9):
    a, b = n // 4, n // 3
    total = factorial(n - a)
    for k in range(a):
        total *= b - k
    return total


def check(n=9):
    # ways[mask] = number of one-to-one choices for the first numbers with the images in mask
    ways = {0: 1}
    for k in range(1, n + 1):
        new = {}
        for mask, w in ways.items():
            for v in range(1, n + 1):
                if not mask >> v & 1 and (k % 4 or v % 3 == 0):
                    new[mask | 1 << v] = new.get(mask | 1 << v, 0) + w
        ways = new
    assert len(ways) == 1
    return sum(ways.values())
