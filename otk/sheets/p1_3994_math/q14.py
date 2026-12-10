"""ข้อ 14 — 67, 77, 87, 97 goes from least to greatest (option 1).

The answer is the 1-based option that lists the numbers from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[67, 77, 87, 97], [59, 95, 65, 56], [98, 88, 78, 68]]}
ANSWER = 1
VARIANTS = [{'opts': [[98, 88, 78, 68], [59, 95, 65, 56], [67, 77, 87, 97]]}, {'opts': [[67, 87, 77, 97], [56, 59, 65, 95], [98, 88, 78, 68]]}, {'opts': [[67, 87, 77, 97], [59, 95, 65, 56], [68, 78, 88, 98]]}]


def solve(opts=[[67, 77, 87, 97], [59, 95, 65, 56], [98, 88, 78, 68]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] < s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[67, 77, 87, 97], [59, 95, 65, 56], [98, 88, 78, 68]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
