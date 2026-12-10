"""ข้อ 12 — the cross's five numbers average its centre: 90 ÷ 5 = 18. With 1 March a Tuesday, 17, 18, 19 March fall on Thursday,
Friday, Saturday (option 4).

The answer is the option. ``first`` is the weekday of the 1st (0 = Sunday). ``check`` lays out the month and tries every cross."""

from fractions import Fraction

PARAMS = {'total': 90, 'first': 2}
ANSWER = 4
VARIANTS = [{'first': 0}, {'total': 75, 'first': 2}, {'first': 4, 'total': 95}]
NOTE = 'Options 1–4 start the three days on Monday to Thursday.'


def solve(total=90, first=2):
    c = Fraction(total, 5)
    wd = (first + int(c) - 1) % 7
    starts = {1: 1, 2: 2, 3: 3, 4: 4}                  # option -> weekday of the first of the three days
    want = (wd - 1) % 7
    hit = [k for k, v in starts.items() if v == want]
    return hit[0] if hit else None


def check(total=90, first=2):
    cells = {d: divmod(first + d - 1, 7) for d in range(1, 32)}
    pos = {v: d for d, v in cells.items()}
    for d in range(1, 32):
        r, c = cells[d]
        nb = [pos.get((r, c - 1)), pos.get((r, c + 1)), pos.get((r - 1, c)), pos.get((r + 1, c))]
        if all(nb) and d + sum(nb) == total:
            wd = c - 1
            return {1: 1, 2: 2, 3: 3, 4: 4}.get(wd) if 1 <= wd <= 4 else None
    return None
