"""ข้อ 10 — 0, 1, 2 goes from least to greatest (option 2).

The answer is the 1-based option that lists the numbers from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[5, 4, 3], [0, 1, 2], [7, 5, 6]]}
ANSWER = 2
VARIANTS = [{'opts': [[0, 1, 2], [5, 4, 3], [7, 5, 6]]}, {'opts': [[5, 4, 3], [2, 1, 0], [5, 6, 7]]}, {'opts': [[3, 4, 5], [1, 0, 2], [7, 5, 6]]}]


def solve(opts=[[5, 4, 3], [0, 1, 2], [7, 5, 6]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] < s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[5, 4, 3], [0, 1, 2], [7, 5, 6]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
