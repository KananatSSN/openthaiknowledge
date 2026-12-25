"""ข้อ 13 — A = [−3/2, 1] ∩ [−1, 5] = [−1, 1] and B = (−6, 0) ∪ (0, 1). A − B = {0, 1}: choice 2.

A is taken as the whole set where the statement holds, and the condition is |x − 2| ≤ r. The answer lists the true choices.
``check`` compares the sets on a grid of twentieths."""
from fractions import Fraction

PARAMS = {'r': 3}
ANSWER = (2,)
VARIANTS = [{'r': 2}, {'r': Fraction(3, 2)}, {'r': Fraction(5, 2)}]


def solve(r):
    low = max(Fraction(-3, 2), 2 - r)                    # A = [low, 1], and 1 is never in B
    return ((2,) if low <= 0 else ()) + ((4,) if low >= 0 else ())


def check(r):
    grid = [Fraction(k, 20) for k in range(-200, 101)]
    A = {x for x in grid if 2 * x * x + x - 3 <= 0 and abs(x - 2) <= r}
    B = {x for x in grid if x != 0 and 6 / (x * x) - 5 / x - 1 > 0}
    facts = (A <= B, len(A - B) == 2, A ^ B == {x for x in grid if -6 < x < 1}, {x for x in grid if -6 < x < 0} <= B - A)
    return tuple(i for i, t in enumerate(facts, 1) if t)
