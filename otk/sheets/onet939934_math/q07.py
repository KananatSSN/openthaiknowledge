"""ข้อ 7 — A = [−3, 1] and B = {0, 1} ⊂ A, so B − A = ∅.

``check`` tests the statements on a grid of numbers."""
PARAMS = {'r': 2}                               # |x + 1| ≤ r
ANSWER = 3
VARIANTS = [{'r': 1}]                           # A = [−2, 0]: then A ∩ B = {0}


def solve(r=2):
    b = {0, 1}
    inside = {x for x in b if -1 - r <= x <= r - 1}
    return 1 if inside == {0} else 3 if inside == b else 0


def check(r=2):
    grid = [k / 4 for k in range(-40, 41)]
    A, B = {x for x in grid if abs(x + 1) <= r}, {x for x in grid if x * x - x == 0}
    U = set(grid)
    t = (A & B == {0}, A | B == B, not B - A, A - B == A, (U - A) | (U - B) == {x for x in grid if x > 1})
    return sum(i for i, v in enumerate(t, 1) if v)
