"""ข้อ 9 — from 16.30 to 18.20 is 110 minutes (option 2).

The answer is the minutes between two clock times (hours, minutes). ``check`` ticks minute by minute."""

PARAMS = {'a': (16, 30), 'b': (18, 20)}
ANSWER = 110
VARIANTS = [{'b': (18, 50)}, {'a': (15, 45)}, {'a': (9, 5), 'b': (10, 0)}]


def solve(a=(16, 30), b=(18, 20)):
    return (b[0] * 60 + b[1]) - (a[0] * 60 + a[1])


def check(a=(16, 30), b=(18, 20)):
    h, m, k = a[0], a[1], 0
    while (h, m) != b:
        m += 1
        if m == 60:
            h, m = h + 1, 0
        k += 1
    return k
