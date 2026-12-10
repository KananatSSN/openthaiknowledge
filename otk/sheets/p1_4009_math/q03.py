"""ข้อ 3 — 29, 28, 27, 26 goes down by 1 (option 3).

The answer is the 1-based option that goes down by 1 each time. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[10, 12, 14, 16], [55, 56, 57, 58], [29, 28, 27, 26]]}
ANSWER = 3
VARIANTS = [{'opts': [[29, 28, 27, 26], [10, 12, 14, 16], [55, 56, 57, 58]]}, {'opts': [[10, 12, 14, 16], [58, 57, 56, 55], [29, 27, 25, 23]]}, {'opts': [[16, 15, 14, 13], [55, 56, 57, 58], [26, 27, 28, 29]]}]


def solve(opts=[[10, 12, 14, 16], [55, 56, 57, 58], [29, 28, 27, 26]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j + 1] - s[j] == -1 for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[10, 12, 14, 16], [55, 56, 57, 58], [29, 28, 27, 26]]):
    ok = []
    for i, s in enumerate(opts):
        if s == [s[0] + (-1) * j for j in range(len(s))]:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
