"""ข้อ 18 — [S_n : ⟨(1 3 4 5)⟩] = n!/4 = I (I = 180): n! = 720, n = 6.

The answer is n. ``check`` builds the 4-cycle's subgroup in S_n and counts its cosets for n = 5…8 until the index matches.
"""

import math

from otk.sheets.ssru72745_math._grp import closure, compose, cycle, symmetric

PARAMS = {"I": 180}
ANSWER = 6
VARIANTS = [{"I": 30}, {"I": 10080}, {"I": 1260}]


def solve(I=180):  # noqa: E741
    n = 1
    while math.factorial(n) < 4 * I:
        n += 1
    return n if math.factorial(n) == 4 * I else None


def check(I=180):  # noqa: E741
    for n in range(5, 9):
        H = closure([cycle(n, 1, 3, 4, 5)], n)
        if len({frozenset(compose(h, g) for h in H) for g in symmetric(n)}) == I:
            return n
    return None
