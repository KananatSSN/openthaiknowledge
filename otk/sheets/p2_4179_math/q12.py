"""ข้อ 12 — 523, 532, 667, 681 increase (option 3).

The answer is the 1-based option that lists the numbers from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[132, 123, 213, 210], [358, 338, 470, 476], [523, 532, 667, 681]]}
ANSWER = 3
VARIANTS = [{'opts': [[523, 532, 667, 681], [132, 123, 213, 210], [358, 338, 470, 476]]}, {'opts': [[123, 132, 210, 213], [358, 338, 470, 476], [523, 532, 687, 681]]}, {'opts': [[132, 123, 213, 210], [338, 358, 470, 476], [532, 523, 667, 681]]}]


def solve(opts=[[132, 123, 213, 210], [358, 338, 470, 476], [523, 532, 667, 681]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] < s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[132, 123, 213, 210], [358, 338, 470, 476], [523, 532, 667, 681]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s)):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
