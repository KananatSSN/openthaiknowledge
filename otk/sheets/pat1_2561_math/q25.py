"""ข้อ 25 — A = {−5, −4, 0, 3, 4}, B = {−5, −4}, C = {0, 3}: A − C has 3 members and B ∪ C has 4, so 12 pairs.

B is x² > kx. ``check`` counts ordered pairs directly from the conditions."""
import math

PARAMS = {'U': (-5, -4, 0, 1, 2, 3, 4), 'k': 5}
ANSWER = 12
VARIANTS = [{'k': 2}, {'U': (-3, -1, 0, 1, 2, 3, 8)}, {'U': tuple(range(-6, 10)), 'k': 3}]


def solve(U, k):
    U = set(U)
    A = {x for x in U if 2 * x - 1 not in U}
    B = {x for x in U if x * x > k * x}
    C = {x for x in U if x + 1 >= 0 and math.isqrt(x + 1) ** 2 == x + 1 and math.isqrt(x + 1) in U}
    return len(A - C) * len(B | C)


def check(U, k):
    in_c = lambda x: any(t >= 0 and t * t == x + 1 for t in U)
    return sum(1 for x in U for y in U
               if all(2 * x - 1 != u for u in U) and not in_c(x) and (y * (y - k) > 0 or in_c(y)))
