"""ข้อ 14 — the 10th and 11th months (October 31 days, November 30 days) have 61 days (option 1).

The answer is the days in months a and b of a common year. ``solve`` uses the month-length table; ``check`` uses the knuckle rule (31 days on a knuckle, 30 in a gap, February 28)."""

PARAMS = {'a': 10, 'b': 11}
ANSWER = 61
VARIANTS = [{'a': 1, 'b': 2}, {'a': 7, 'b': 8}, {'a': 4, 'b': 9}]


def solve(a=10, b=11):
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return days[a - 1] + days[b - 1]


def check(a=10, b=11):
    def length(m):
        if m == 2:
            return 28
        k = m if m <= 7 else m - 7
        return 31 if k % 2 == 1 else 30
    return length(a) + length(b)
