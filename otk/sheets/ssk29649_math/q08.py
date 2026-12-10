"""ข้อ 1.8 — the times are 74.51, 85.6, 59.15 and 73 s: C, D, A, B finish in that order, so A is third (statement 1); D is second, A and D
differ by 1.51 s and first to last is 26.45 s.

The answer is the true statement. Times are in hundredths of a second. ``check`` sorts runners."""

PARAMS = {'t': (7451, 8560, 5915, 7300)}
ANSWER = 1
VARIANTS = [{'t': (7451, 8560, 5915, 5800)}, {'t': (6000, 8560, 5915, 7300)}, {'t': (7451, 8560, 7400, 7300)}]


def solve(t=(7451, 8560, 5915, 7300)):
    order = sorted(range(4), key=lambda i: t[i])
    sts = [order.index(0) == 2, order[0] == 3, abs(t[0] - t[3]) == 1501, t[order[-1]] - t[order[0]] == 2725]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(t=(7451, 8560, 5915, 7300)):
    rank = {r: i + 1 for i, r in enumerate(sorted("ABCD", key=lambda c: t["ABCD".index(c)]))}
    sts = [rank["A"] == 3, rank["D"] == 1, abs(t[0] - t[3]) / 100 == 15.01, (max(t) - min(t)) / 100 == 27.25]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
