"""ข้อ 1.12 — the reading times are 60, 30, 15 and 55 minutes: only "Nam reads less than Som" holds (statement 3).

The answer is the true statement. Times are minutes after midnight. ``check`` steps minute by minute."""

PARAMS = {'t': ((1090, 1150), (1050, 1080), (1160, 1175), (1145, 1200))}
ANSWER = 3
VARIANTS = [{'t': ((1090, 1150), (1050, 1080), (1160, 1175), (1145, 1150))}, {'t': ((1090, 1100), (1050, 1080), (1160, 1175), (1145, 1200))}, {'t': ((1090, 1150), (1050, 1160), (1160, 1175), (1145, 1200))}]


def solve(t=((1090, 1150), (1050, 1080), (1160, 1175), (1145, 1200))):
    d = [b - a for a, b in t]
    k, r, n, s = d
    sts = [s == min(d), r > k, n < s, r > k > s]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(t=((1090, 1150), (1050, 1080), (1160, 1175), (1145, 1200))):
    d = [sum(1 for m in range(a, b)) for a, b in t]
    k, r, n, s = d
    sts = [all(s <= x for x in d) and d.count(s) == 1, r - k > 0, s - n > 0, k - s > 0 and r - k > 0]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
