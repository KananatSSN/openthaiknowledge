"""ข้อ 15 — 36 days after a Wednesday: Thursday. The answer is the option number.

``check`` walks through the days; w is the weekday of 1 March (0 for Monday)."""
PARAMS = {'w': 2}
ANSWER = 4
VARIANTS = [{'w': 0}]


def solve(w=2):
    return (w + 31 + 5) % 7 + 1


def check(w=2):
    day, month, k = 1, 3, w
    while (day, month) != (6, 4):
        day, k = day + 1, (k + 1) % 7
        if day == 32:
            day, month = 1, 4
    return k + 1

