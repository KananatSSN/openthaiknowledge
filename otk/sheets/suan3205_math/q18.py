"""ข้อ 18 — ค.ร.น.(2, 6, 9) = 18; the other sets give 12, 36 and 36 (option 2).

The answer is the option. ``check`` steps through multiples."""

PARAMS = {'sets': ((2, 4, 12), (2, 6, 9), (3, 4, 9), (4, 6, 9)), 'n': 18}
ANSWER = 2
VARIANTS = [{'n': 36}, {'n': 12}, {'sets': ((2, 9), (3, 6), (6, 9))}]


def solve(sets=((2, 4, 12), (2, 6, 9), (3, 4, 9), (4, 6, 9)), n=18):
    import math
    sts = [math.lcm(*s) == n for s in sets]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(sets=((2, 4, 12), (2, 6, 9), (3, 4, 9), (4, 6, 9)), n=18):
    sts = [next(m for m in range(1, 10 ** 4) if all(m % x == 0 for x in s)) == n for s in sets]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
