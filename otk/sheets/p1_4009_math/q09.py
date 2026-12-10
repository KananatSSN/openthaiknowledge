"""ข้อ 9 — 87, 76, 65, 54 goes from greatest to least (option 1).

The answer is the 1-based option that lists the numbers from greatest to least. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[87, 76, 65, 54], [63, 78, 24, 44], [66, 77, 88, 99]]}
ANSWER = 1
VARIANTS = [{'opts': [[63, 78, 24, 44], [66, 77, 88, 99], [87, 76, 65, 54]]}, {'opts': [[54, 65, 76, 87], [63, 78, 24, 44], [87, 76, 65, 54]]}, {'opts': [[63, 78, 24, 44], [66, 77, 88, 99], [87, 76, 65, 54]]}]


def solve(opts=[[87, 76, 65, 54], [63, 78, 24, 44], [66, 77, 88, 99]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] > s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[87, 76, 65, 54], [63, 78, 24, 44], [66, 77, 88, 99]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s), reverse=True):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
