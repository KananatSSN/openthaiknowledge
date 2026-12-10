"""ข้อ 13 — each element lies in one or two of A, B, C (all three is excluded, none breaks the union): 3 + 3 = 6 choices, so 6¹⁵.

The answer is the count for n elements. ``check`` tries every assignment for small n and multiplies out."""

PARAMS = {'n': 15}
ANSWER = 470184984576
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 10}]


def solve(n=15):
    return 6 ** n


def check(n=15):
    from itertools import product
    per = sum(1 for a, b, c in product((0, 1), repeat=3) if (a or b or c) and not (a and b and c))
    return per ** n
