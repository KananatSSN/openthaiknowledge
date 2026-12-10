"""ข้อ 35 — the terms are n(n + 1); two-digit ones are n = 3-9 (14 digits) and three-digit ones n = 10-18 (27): 41 digits.

The answer is the digit count. ``check`` writes the digits out."""

PARAMS = {'last': 342}
ANSWER = 41
VARIANTS = [{'last': 132}, {'last': 90}, {'last': 9900}]


def solve(last=342):
    total, n = 0, 1
    while n * (n + 1) <= last:
        d = len(str(n * (n + 1)))
        total += d if d >= 2 else 0
        n += 1
    return total


def check(last=342):
    s, n = "", 1
    while n * (n + 1) <= last:
        if n * (n + 1) >= 10:
            s += str(n * (n + 1))
        n += 1
    return len(s)
