"""ข้อ 15 — f(3) ≠ f(4) leaves 2·2³ = 16 functions f, and g must use both 3 and 4: 2⁵ − 2 = 30. Together 480.

``n`` is the 5 of A = {1, …, 5}. ``check`` lists all pairs."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 480
VARIANTS = [{'n': 4}, {'n': 6}, {'n': 7}]


def solve(n):
    return 2 ** (n - 1) * (2 ** n - 2)


def check(n):
    F = list(product((1, 2), repeat=n))
    G = list(product((3, 4), repeat=n))
    return sum(len({f[c - 1] for c in g}) == 2 for f in F for g in G)
