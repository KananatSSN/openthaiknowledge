"""ข้อ 17 — 4a + 11 = 83 gives 18, 19, 20 and 26.

``check`` puts the frame on every place of the calendar; s is the sum 83."""
from fractions import Fraction

PARAMS = {'s': 83}
ANSWER = 26
VARIANTS = [{'s': 51}]


def solve(s=83):
    return Fraction(s - 1 - 2 - 8, 4) + 8


def check(s=83):
    day = {(d // 7, d % 7): d + 1 for d in range(31)}
    out = []
    for r in range(5):
        for c in range(5):
            cells = ((r, c), (r, c + 1), (r, c + 2), (r + 1, c + 1))
            if all(p in day for p in cells) and sum(day[p] for p in cells) == s:
                out.append(max(day[p] for p in cells))
    return out[0] if len(out) == 1 else None

