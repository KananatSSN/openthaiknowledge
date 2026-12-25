"""ข้อ 25 — f is a permutation made of circles of 1 or 3: 1 + C(7, 3)·2 + 280 = 351.

``n`` is the 7. ``solve`` follows the circle of the last member; ``check`` lists the permutations."""
from itertools import permutations

PARAMS = {'n': 7}
ANSWER = 351
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 6}]


def solve(n):
    a = [1, 1, 1]
    for k in range(3, n + 1):
        a.append(a[k - 1] + (k - 1) * (k - 2) * a[k - 3])
    return a[n]


def check(n):
    return sum(all(f[f[f[k]]] == k for k in range(n)) for f in permutations(range(n)))
