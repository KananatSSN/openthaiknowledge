"""ข้อ 23 — B − A = 49, so A = 98 and the third week is 11 to 17.

``check`` tries every first day of the month; w is the day asked for (0 is Sunday)."""
PARAMS = {'w': 0}
ANSWER = 25
VARIANTS = [{'w': 1}]


def solve(w=0):
    middle = 2 * 49 // 7
    sunday = middle - 3
    return max(d for d in range(sunday + w, 31, 7))


def check(w=0):
    for first in range(7):                    # weekday of the 1st
        week = [[d for d in range(1, 31) if (d + first - 1) // 7 == k] for k in range(6)]
        a, b = sum(week[2]), sum(week[3])
        if a == 2 * (b - a):
            return max(d for d in range(1, 31) if (d + first - 1) % 7 == w)

