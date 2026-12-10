"""ข้อ 10 — 77, 64, 32, 20 goes from greatest to least (option 2).

The answer is the 1-based option that lists the numbers from greatest to least. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[25, 35, 45, 55], [77, 64, 32, 20], [67, 79, 82, 99]]}
ANSWER = 2
VARIANTS = [{'opts': [[77, 64, 32, 20], [25, 35, 45, 55], [67, 79, 82, 99]]}, {'opts': [[25, 35, 45, 55], [20, 32, 64, 77], [77, 64, 32, 20]]}, {'opts': [[25, 35, 45, 55], [67, 79, 82, 99], [77, 64, 32, 20]]}]


def solve(opts=[[25, 35, 45, 55], [77, 64, 32, 20], [67, 79, 82, 99]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] > s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[25, 35, 45, 55], [77, 64, 32, 20], [67, 79, 82, 99]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s), reverse=True):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
