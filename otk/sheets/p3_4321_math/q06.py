"""ข้อ 6 — the first pattern goes up by 50, the other three by 25 (option 1).

The answer is the 1-based option that steps by a different amount from the other three. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[91248, 91298, 91348, 91398], [81311, 81336, 81361, 81386], [71495, 71520, 71545, 71570], [61629, 61654, 61679, 61704]]}
ANSWER = 1
VARIANTS = [{'opts': [[81311, 81336, 81361, 81386], [91248, 91298, 91348, 91398], [71495, 71520, 71545, 71570], [61629, 61654, 61679, 61704]]}, {'opts': [[91248, 91273, 91298, 91323], [81311, 81336, 81361, 81386], [71495, 71520, 71545, 71570], [61629, 61729, 61829, 61929]]}, {'opts': [[91248, 91273, 91298, 91323], [81311, 81336, 81361, 81386], [71495, 71505, 71515, 71525], [61629, 61654, 61679, 61704]]}]


def solve(opts=[[91248, 91298, 91348, 91398], [81311, 81336, 81361, 81386], [71495, 71520, 71545, 71570], [61629, 61654, 61679, 61704]]):
    ok = [i + 1 for i, s in enumerate(opts) if [t[1] - t[0] for t in opts].count(s[1] - s[0]) == 1]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[91248, 91298, 91348, 91398], [81311, 81336, 81361, 81386], [71495, 71520, 71545, 71570], [61629, 61654, 61679, 61704]]):
    ok = []
    for i, s in enumerate(opts):
        if [t[-1] - t[0] for t in opts].count(s[-1] - s[0]) == 1:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
