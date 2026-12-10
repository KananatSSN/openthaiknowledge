"""ข้อ 1.5 — three results are 24,766 and 11,357 + 13,040 = 24,397 differs (option 3).

The answer is the odd one out. ``check`` uses a counting dictionary."""

PARAMS = {'ops': ((15426, 9340), (456752, -431986), (11357, 13040), (246123, -221357))}
ANSWER = 3
VARIANTS = [{'ops': ((15426, 9340), (456752, -431986), (11357, 13409), (246123, -220357))}, {'ops': ((1, 2), (5, -2), (6, -3), (9, -5))}, {'ops': ((10, 5), (20, -5), (12, 3))}]


def solve(ops=((15426, 9340), (456752, -431986), (11357, 13040), (246123, -221357))):
    v = [a + b for a, b in ops]
    odd = [i + 1 for i, x in enumerate(v) if v.count(x) == 1]
    return odd[0] if len(odd) == 1 else (tuple(odd) if odd else 0)


def check(ops=((15426, 9340), (456752, -431986), (11357, 13040), (246123, -221357))):
    v = [a + b for a, b in ops]
    c = {}
    for x in v:
        c[x] = c.get(x, 0) + 1
    odd = [i + 1 for i, x in enumerate(v) if c[x] == 1]
    return odd[0] if len(odd) == 1 else (tuple(odd) if odd else 0)
