"""ข้อ 11 — 20, 30, 40, 50 goes from least to greatest (option 3).

The answer is the 1-based option that lists the numbers from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[98, 77, 32, 10], [65, 33, 12, 26], [20, 30, 40, 50]]}
ANSWER = 3
VARIANTS = [{'opts': [[20, 30, 40, 50], [98, 77, 32, 10], [65, 33, 12, 26]]}, {'opts': [[98, 77, 32, 10], [20, 30, 40, 50], [50, 40, 30, 20]]}, {'opts': [[65, 33, 12, 26], [20, 30, 40, 50], [98, 77, 32, 10]]}]


def solve(opts=[[98, 77, 32, 10], [65, 33, 12, 26], [20, 30, 40, 50]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] < s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[98, 77, 32, 10], [65, 33, 12, 26], [20, 30, 40, 50]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
