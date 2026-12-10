"""ข้อ 8 — 78, 45, 36, 12 goes from greatest to least (option 2).

The answer is the 1-based option that lists the numbers from greatest to least. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[12, 36, 45, 78], [78, 45, 36, 12], [78, 36, 45, 12]]}
ANSWER = 2
VARIANTS = [{'opts': [[78, 45, 36, 12], [12, 36, 45, 78], [78, 36, 45, 12]]}, {'opts': [[12, 36, 45, 78], [12, 36, 45, 78], [78, 45, 36, 12]]}, {'opts': [[12, 36, 45, 78], [78, 36, 45, 12], [78, 45, 36, 12]]}]


def solve(opts=[[12, 36, 45, 78], [78, 45, 36, 12], [78, 36, 45, 12]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] > s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[12, 36, 45, 78], [78, 45, 36, 12], [78, 36, 45, 12]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s), reverse=True):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
