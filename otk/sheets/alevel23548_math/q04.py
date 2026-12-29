"""ข้อ 4 — A = {−3, 0}, B = {−2, −1, 0, 1, 2}, C = {0, 1}: the union has 6 members, and the other four options fail.

``check`` counts on a half-integer grid; k is the bound in B."""
PARAMS = {'k': 3}
ANSWER = 'n(A ∪ B ∪ C) = 6'
VARIANTS = [{'k': 5}]


def solve(k=3):
    A, B, C = {-3, 0}, set(range(1 - k, k)), {0, 1}
    assert A & B and len(A & B & C) != 2 and len(B - (A | C)) != 1
    return f'n(A ∪ B ∪ C) = {len(A | B | C)}'


def check(k=3):
    # |x + 1| + |x + 2| is linear between half-integer points
    grid = [x / 2 for x in range(-40, 41)]
    A = {x for x in grid if abs(x + 1) + abs(x + 2) == 3}
    B = {x for x in grid if x == int(x) and abs(x) < k}
    C = {x for x in grid if x == int(x) and (x + 1) * (2 - x) > 0}
    return f'n(A ∪ B ∪ C) = {sum(x in A or x in B or x in C for x in grid)}'
