"""ข้อ 8 — the nine known values are all different, so a mode needs x to repeat one of them, and then the mode is x;
(x + 99)/10 = x gives x = 11, which is in the list.

The answer is x. ``solve`` solves the mean equation; ``check`` tries each known value as x."""

from fractions import Fraction as F

PARAMS = {'known': (12, 14, F(25, 2), 11, F(19, 2), 8, 10, F(23, 2), F(21, 2))}
ANSWER = 11
VARIANTS = [{'known': (1, 2, 3, 4, 5)}, {'known': (5, 9, 13, 16, 22)}, {'known': (4, 6, 8, 10, 12, 14, 16)}]


def solve(known=PARAMS['known']):
    x = F(sum(known)) / len(known)                    # (x + Σ)/(n + 1) = x
    return x if x in known else None


def check(known=PARAMS['known']):
    hits = []
    for x in known:
        d = list(known) + [x]
        if F(sum(d)) / len(d) == x:
            hits.append(x)
    return hits[0] if len(hits) == 1 else None
