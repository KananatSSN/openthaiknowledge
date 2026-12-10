"""ข้อ 13 — 95, 94, 93, 92 goes from greatest to least (option 1).

The answer is the 1-based option that lists the numbers from greatest to least. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[95, 94, 93, 92], [29, 39, 49, 59], [46, 64, 54, 45]]}
ANSWER = 1
VARIANTS = [{'opts': [[29, 39, 49, 59], [95, 94, 93, 92], [46, 64, 54, 45]]}, {'opts': [[95, 94, 92, 93], [59, 49, 39, 29], [46, 64, 54, 45]]}, {'opts': [[95, 94, 92, 93], [29, 39, 49, 59], [64, 54, 46, 45]]}]


def solve(opts=[[95, 94, 93, 92], [29, 39, 49, 59], [46, 64, 54, 45]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] > s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[95, 94, 93, 92], [29, 39, 49, 59], [46, 64, 54, 45]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s), reverse=True):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
