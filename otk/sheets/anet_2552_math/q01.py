"""ข้อ 1 — ก holds for x = 3 (√5 < 3) but not for 2 (2 < 2); ข needs a negative member. {−2, 0, 3} has both.

``c`` and ``k`` are the 2 under the root and the 3 of 3x. The answer lists the universes that fit. ``check`` tests each member."""
import math

PARAMS = {'c': 2, 'k': 3}
ANSWER = (2,)
VARIANTS = [{'c': 1}, {'c': 8}, {'k': 1}]
SETS = ((-2, 0, 2), (-2, 0, 3), (0, 1, 2), (0, 1, 3))


def solve(c, k):
    # x² − x − c grows for x ≥ 1, so the largest member decides ก
    return tuple(i for i, U in enumerate(SETS, 1) if max(U) ** 2 - max(U) > c and (min(U) < 0 or k < 2))


def check(c, k):
    return tuple(i for i, U in enumerate(SETS, 1) if any(math.sqrt(abs(x) + c) < x - 1e-12 for x in U) and any(2 * abs(x) > k * x for x in U))
