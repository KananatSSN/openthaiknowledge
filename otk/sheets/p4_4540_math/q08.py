"""ข้อ 8 — lunch runs from 11.45 to 12.55: 70 minutes (option 4).

The answer is the minutes between two clock times (hours, minutes). ``check`` ticks minute by minute."""

PARAMS = {'a': (11, 45), 'b': (12, 55)}
ANSWER = 70
VARIANTS = [{'b': (12, 30)}, {'a': (11, 15)}, {'a': (8, 15), 'b': (8, 45)}]


def solve(a=(11, 45), b=(12, 55)):
    return (b[0] * 60 + b[1]) - (a[0] * 60 + a[1])


def check(a=(11, 45), b=(12, 55)):
    h, m, k = a[0], a[1], 0
    while (h, m) != b:
        m += 1
        if m == 60:
            h, m = h + 1, 0
        k += 1
    return k
