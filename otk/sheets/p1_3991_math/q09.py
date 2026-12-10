"""ข้อ 9 — 9, 8, 7 goes from greatest to least (option 3).

The answer is the 1-based option that lists the numbers from greatest to least. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[8, 9, 7], [6, 7, 8], [9, 8, 7]]}
ANSWER = 3
VARIANTS = [{'opts': [[9, 8, 7], [8, 9, 7], [6, 7, 8]]}, {'opts': [[8, 7, 6], [6, 7, 8], [9, 7, 8]]}, {'opts': [[8, 9, 7], [8, 6, 5], [7, 8, 9]]}]


def solve(opts=[[8, 9, 7], [6, 7, 8], [9, 8, 7]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] > s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[8, 9, 7], [6, 7, 8], [9, 8, 7]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s), reverse=True):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
