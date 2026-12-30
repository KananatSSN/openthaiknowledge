"""ข้อ 20 — The Wednesdays are 2, 9, 16, 23, 30, the Sundays 6, 13, 20, 27.

``check`` tries every first day of the month; w is the sum of the Wednesdays."""
PARAMS = {'w': 80}
ANSWER = 66
VARIANTS = [{'w': 75}]


def solve(w=80):
    first = next(d for d in range(1, 8) if sum(range(d, 32, 7)) == w)
    sunday = (first + 4 - 1) % 7 + 1
    return sum(range(sunday, 32, 7))


def check(w=80):
    found = set()
    for start in range(7):                     # weekday of the first of May, 0 for Sunday
        days = [(start + d - 1) % 7 for d in range(1, 32)]
        if sum(d for d, x in enumerate(days, 1) if x == 3) == w:
            found.add(sum(d for d, x in enumerate(days, 1) if x == 0))
    return found.pop() if len(found) == 1 else None

