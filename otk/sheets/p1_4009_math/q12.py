"""ข้อ 12 — 13, 35, 49, 61 goes from least to greatest (option 1).

The answer is the 1-based option that lists the numbers from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[13, 35, 49, 61], [98, 55, 43, 11], [66, 55, 44, 33]]}
ANSWER = 1
VARIANTS = [{'opts': [[98, 55, 43, 11], [66, 55, 44, 33], [13, 35, 49, 61]]}, {'opts': [[61, 49, 35, 13], [98, 55, 43, 11], [13, 35, 49, 61]]}, {'opts': [[98, 55, 43, 11], [66, 55, 44, 33], [13, 35, 49, 61]]}]


def solve(opts=[[13, 35, 49, 61], [98, 55, 43, 11], [66, 55, 44, 33]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] < s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[13, 35, 49, 61], [98, 55, 43, 11], [66, 55, 44, 33]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
