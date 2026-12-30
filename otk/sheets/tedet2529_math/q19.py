"""ข้อ 19 — Only for door 3 is just one sentence true.

``check`` tests the three doors; n is the number of true sentences."""
PARAMS = {'n': 1}
ANSWER = 3
VARIANTS = [{'n': 3}]


def solve(n=1):
    return next(d for d in (1, 2, 3) if (d == 1) + (d != 2) + (d == 1) == n)


def check(n=1):
    # the first and the third sentence say the same, so both are false when n is 1
    same = n >= 2
    doors = {1} if same else {2, 3}
    second = n - 2 * same
    doors = {d for d in doors if (d != 2) == second}
    return doors.pop() if len(doors) == 1 else None

