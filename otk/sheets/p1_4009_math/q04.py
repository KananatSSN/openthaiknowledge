"""ข้อ 4 — 54, 53, 52, 51 goes down by 1 (option 2).

The answer is the 1-based option that goes down by 1 each time. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[50, 55, 60, 65], [54, 53, 52, 51], [50, 51, 52, 53]]}
ANSWER = 2
VARIANTS = [{'opts': [[54, 53, 52, 51], [50, 55, 60, 65], [50, 51, 52, 53]]}, {'opts': [[50, 55, 60, 65], [54, 52, 50, 48], [53, 52, 51, 50]]}, {'opts': [[65, 64, 63, 62], [51, 52, 53, 54], [50, 51, 52, 53]]}]


def solve(opts=[[50, 55, 60, 65], [54, 53, 52, 51], [50, 51, 52, 53]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j + 1] - s[j] == -1 for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[50, 55, 60, 65], [54, 53, 52, 51], [50, 51, 52, 53]]):
    ok = []
    for i, s in enumerate(opts):
        if s == [s[0] + (-1) * j for j in range(len(s))]:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
