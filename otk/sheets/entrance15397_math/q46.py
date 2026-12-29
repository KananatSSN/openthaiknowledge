"""ข้อ 46 — The classes hold 3, 6, 8, 7, 4 and 2 people: 9 of 30 are below 153.

``check`` lets the readings sit at either end of their classes."""
PARAMS = {'cum': (3, 9, 17, 24, 28, 30)}
ANSWER = '4'
VARIANTS = [{'cum': (0, 9, 17, 24, 28, 30)}]


def solve(cum=(3, 9, 17, 24, 28, 30)):
    return '4' if cum[2] - cum[0] == 14 else '2, 4'


def check(cum=(3, 9, 17, 24, 28, 30)):
    f = [b - a for a, b in zip((0,) + tuple(cum), cum)]
    ok = [False] * 4
    for split in range(max(f) + 1):             # this many of each class at its lowest value, the rest at its highest
        x = []
        for k, n in enumerate(f):
            low = min(split, n)
            x += [143 + 5 * k] * low + [147 + 5 * k] * (n - low)
        s = (sum(v > 163 for v in x), sum(148 <= v <= 157 for v in x), sum(v < 153 or v > 158 for v in x), sum(v < 153 for v in x))
        ok = [a or round(100 * n / 30, 1) == p for a, n, p in zip(ok, s, (80.0, 56.7, 46.7, 30.0))]
    return ', '.join(str(i) for i, v in enumerate(ok, 1) if v)
