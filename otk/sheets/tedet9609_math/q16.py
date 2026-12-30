"""ข้อ 16 — 8 and 24 June, so 30 June is a Tuesday. The answer is the option number.

``check`` lays out the calendar; s is the sum."""
PARAMS = {'s': 32}
ANSWER = 2
VARIANTS = [{'s': 30}]


def solve(s=32):
    monday = (s - 16) // 2
    return (30 - monday) % 7 + 1


def check(s=32):
    for blank in range(7):
        # day d stands at place blank + d − 1; Sunday is column 0
        mon, wed = 7 + 1 - blank + 1, 3 * 7 + 3 - blank + 1
        if mon + wed == s:
            return (blank + 30 - 1) % 7

