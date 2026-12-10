"""ข้อ 1 — 40, 41, 42, 43, 44 goes up by 1 (option 1).

The answer is the 1-based option that goes up by 1 each time. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[40, 41, 42, 43, 44], [38, 37, 36, 35], [28, 27, 29, 26]]}
ANSWER = 1
VARIANTS = [{'opts': [[38, 37, 36, 35], [40, 41, 42, 43, 44], [28, 27, 29, 26]]}, {'opts': [[28, 27, 29, 26], [38, 37, 36, 35], [26, 27, 28, 29]]}, {'opts': [[40, 42, 44, 46], [35, 36, 37, 38], [28, 27, 29, 26]]}]


def solve(opts=[[40, 41, 42, 43, 44], [38, 37, 36, 35], [28, 27, 29, 26]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j + 1] - s[j] == 1 for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[40, 41, 42, 43, 44], [38, 37, 36, 35], [28, 27, 29, 26]]):
    ok = []
    for i, s in enumerate(opts):
        if s == [s[0] + (1) * j for j in range(len(s))]:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
