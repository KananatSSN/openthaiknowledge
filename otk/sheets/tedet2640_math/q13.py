"""ข้อ 13 — Two weeks later and two days earlier.

``check`` lays out a month; r is the 2 rows between."""
PARAMS = {'r': 2}
ANSWER = 12
VARIANTS = [{'r': 3}]


def solve(r=2):
    return r * 7 - r


def check(r=2):
    found = set()
    for first in range(7):
        day = {divmod(first + d, 7): d + 1 for d in range(31)}
        found |= {day[a + r, c - r] - v for (a, c), v in day.items() if (a + r, c - r) in day}
    return found.pop() if len(found) == 1 else None

