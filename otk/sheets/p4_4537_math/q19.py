"""ข้อ 19 — the bars read 1, 3, 2, 2 and 4: 12 absences in the week (option 2). The total counts absences day by day, as the key does.

The answer is the sum of the bars. ``check`` adds them one at a time."""

PARAMS = {'bars': [1, 3, 2, 2, 4]}
ANSWER = 12
VARIANTS = [{'bars': [2, 3, 2, 2, 4]}, {'bars': [0, 1, 4, 3, 1]}, {'bars': [4, 4, 4, 4, 4]}]


def solve(bars=[1, 3, 2, 2, 4]):
    return sum(bars)


def check(bars=[1, 3, 2, 2, 4]):
    t = 0
    for b in bars:
        t += b
    return t
