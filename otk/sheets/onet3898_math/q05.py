"""ข้อ 5 — The numbers are 2n + 1: 13, 19 and 17; three steps of 2 are 6. The answer is the option number.

``check`` writes the numbers; d is the 6 of option 4."""
PARAMS = {'d': 6}
ANSWER = 4
VARIANTS = [{'d': 8}]


def solve(d=6):
    return 4 if d == 6 else None


def check(d=6):
    a = [3]
    while len(a) < 10:
        a.append(a[-1] + 2)
    ok = (a[5] == 15, a[8] == 21, a[7] == 3 + 2 * 8, a[9] - a[6] == d)
    return next((k for k, w in enumerate(ok, 1) if w), None)

