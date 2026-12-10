"""ข้อ 13 — 23, 25, 32, 35 goes from least to greatest (option 1).

The answer is the 1-based option that lists the numbers from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[23, 25, 32, 35], [43, 35, 32, 34, 43], [32, 35, 34, 36]]}
ANSWER = 1
VARIANTS = [{'opts': [[32, 35, 34, 36], [23, 25, 32, 35], [43, 35, 32, 34, 43]]}, {'opts': [[23, 32, 25, 35], [43, 35, 32, 34, 43], [32, 34, 35, 36]]}, {'opts': [[23, 32, 25, 35], [32, 34, 35, 43], [32, 35, 34, 36]]}]


def solve(opts=[[23, 25, 32, 35], [43, 35, 32, 34, 43], [32, 35, 34, 36]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] < s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[23, 25, 32, 35], [43, 35, 32, 34, 43], [32, 35, 34, 36]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
