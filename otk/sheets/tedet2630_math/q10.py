"""ข้อ 10 — The 1st, 8th, 15th, 22nd and 29th.

``check`` walks through the month; f is the date of the first Sunday."""
PARAMS = {'f': 1}
ANSWER = 5
VARIANTS = [{'f': 4}]


def solve(f=1):
    return (30 - f) // 7 + 1


def check(f=1):
    return sum((d - f) % 7 == 0 for d in range(1, 31))

