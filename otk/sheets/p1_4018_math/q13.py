"""ข้อ 13 — 70, 73, 75, 79 goes from least to greatest (option 3).

The answer is the 1-based option that lists the numbers from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[32, 37, 36, 41], [59, 54, 49, 43], [70, 73, 75, 79]]}
ANSWER = 3
VARIANTS = [{'opts': [[70, 73, 75, 79], [32, 37, 36, 41], [59, 54, 49, 43]]}, {'opts': [[32, 36, 37, 41], [59, 54, 49, 43], [70, 75, 73, 79]]}, {'opts': [[32, 37, 36, 41], [43, 49, 54, 59], [79, 75, 73, 70]]}]


def solve(opts=[[32, 37, 36, 41], [59, 54, 49, 43], [70, 73, 75, 79]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] < s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[32, 37, 36, 41], [59, 54, 49, 43], [70, 73, 75, 79]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
