"""ข้อ 2 — 11.25 has the long hand on 5 and the short hand between 11 and 12 (option 3).

Each option is (number the long hand points at, number the short hand has passed). The answer is the 1-based option showing the time. ``check`` compares hand angles."""

PARAMS = {'time': (11, 25), 'opts': [(5, 5), (9, 5), (5, 11), (9, 11)]}
ANSWER = 3
VARIANTS = [{'time': (11, 45)}, {'time': (5, 25)}, {'time': (5, 45)}]


def solve(time=(11, 25), opts=[(5, 5), (9, 5), (5, 11), (9, 11)]):
    ok = [i + 1 for i, (lg, sh) in enumerate(opts) if (sh, 5 * lg % 60) == (time[0] % 12 or 12, time[1])]
    return ok[0] if len(ok) == 1 else None


def check(time=(11, 25), opts=[(5, 5), (9, 5), (5, 11), (9, 11)]):
    want_long = time[1] * 6
    want_short = (time[0] % 12) * 30 + time[1] / 2
    ok = [i + 1 for i, (lg, sh) in enumerate(opts) if lg * 30 % 360 == want_long and sh * 30 <= want_short < sh * 30 + 30]
    return ok[0] if len(ok) == 1 else None
