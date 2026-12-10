"""ข้อ 2 — 66, 67, 68, 69 goes up by 1 (option 3).

The answer is the 1-based option that goes up by 1 each time. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[99, 98, 97, 96], [10, 20, 30, 40], [66, 67, 68, 69]]}
ANSWER = 3
VARIANTS = [{'opts': [[66, 67, 68, 69], [99, 98, 97, 96], [10, 20, 30, 40]]}, {'opts': [[96, 97, 98, 99], [10, 20, 30, 40], [66, 68, 70, 72]]}, {'opts': [[99, 98, 97, 96], [10, 11, 12, 13], [66, 67, 69, 70]]}]


def solve(opts=[[99, 98, 97, 96], [10, 20, 30, 40], [66, 67, 68, 69]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j + 1] - s[j] == 1 for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[99, 98, 97, 96], [10, 20, 30, 40], [66, 67, 68, 69]]):
    ok = []
    for i, s in enumerate(opts):
        if s == [s[0] + (1) * j for j in range(len(s))]:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
