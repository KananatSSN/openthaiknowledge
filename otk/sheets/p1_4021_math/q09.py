"""ข้อ 9 — 2, 4, 6 goes from least to greatest (option 2).

The answer is the 1-based option that lists the numbers from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[5, 3, 1], [2, 4, 6], [6, 9, 7]]}
ANSWER = 2
VARIANTS = [{'opts': [[2, 4, 6], [5, 3, 1], [6, 9, 7]]}, {'opts': [[5, 3, 1], [4, 2, 6], [6, 7, 9]]}, {'opts': [[1, 3, 5], [6, 4, 2], [6, 9, 7]]}]


def solve(opts=[[5, 3, 1], [2, 4, 6], [6, 9, 7]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] < s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[5, 3, 1], [2, 4, 6], [6, 9, 7]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
