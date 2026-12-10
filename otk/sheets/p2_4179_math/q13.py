"""ข้อ 13 — 854, 845, 584, 548 decrease (option 1).

The answer is the 1-based option that lists the numbers from greatest to least. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

PARAMS = {'opts': [[854, 845, 584, 548], [763, 736, 637, 673], [398, 389, 379, 397]]}
ANSWER = 1
VARIANTS = [{'opts': [[763, 736, 637, 673], [854, 845, 584, 548], [398, 389, 379, 397]]}, {'opts': [[854, 845, 548, 584], [763, 736, 673, 637], [398, 389, 379, 397]]}, {'opts': [[854, 845, 548, 584], [763, 736, 637, 673], [398, 397, 389, 379]]}]


def solve(opts=[[854, 845, 584, 548], [763, 736, 637, 673], [398, 389, 379, 397]]):
    ok = [i + 1 for i, s in enumerate(opts) if all(s[j] > s[j + 1] for j in range(len(s) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[854, 845, 584, 548], [763, 736, 637, 673], [398, 389, 379, 397]]):
    ok = []
    for i, s in enumerate(opts):
        if s == sorted(set(s), reverse=True):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
