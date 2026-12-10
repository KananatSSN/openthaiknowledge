"""ข้อ 14 — 79, 60, 57, 48 goes from greatest to least (option 3).

The answer is the 1-based option that lists the numbers from greatest to least. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[77, 85, 24, 58], [88, 64, 53, 93], [79, 60, 57, 48]]}
ANSWER = 3
VARIANTS = [{'opts': [[79, 60, 57, 48], [77, 85, 24, 58], [88, 64, 53, 93]]}, {'opts': [[85, 77, 58, 24], [88, 64, 53, 93], [79, 57, 60, 48]]}, {'opts': [[77, 85, 24, 58], [93, 88, 64, 53], [79, 57, 60, 48]]}]


def solve(opts=[[77, 85, 24, 58], [88, 64, 53, 93], [79, 60, 57, 48]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] > s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[77, 85, 24, 58], [88, 64, 53, 93], [79, 60, 57, 48]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s), reverse=True):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
