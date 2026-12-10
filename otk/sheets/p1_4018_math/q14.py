"""ข้อ 14 — 60, 50, 40, 30 goes from greatest to least (option 1).

The answer is the 1-based option that lists the numbers from greatest to least. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[60, 50, 40, 30], [64, 67, 65, 69], [63, 62, 60, 69]]}
ANSWER = 1
VARIANTS = [{'opts': [[64, 67, 65, 69], [60, 50, 40, 30], [63, 62, 60, 69]]}, {'opts': [[60, 40, 50, 30], [64, 67, 65, 69], [69, 63, 62, 60]]}, {'opts': [[30, 40, 50, 60], [69, 67, 65, 64], [63, 62, 60, 69]]}]


def solve(opts=[[60, 50, 40, 30], [64, 67, 65, 69], [63, 62, 60, 69]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] > s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[60, 50, 40, 30], [64, 67, 65, 69], [63, 62, 60, 69]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s), reverse=True):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
