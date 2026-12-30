"""ข้อ 11 — 4 ◎ 1 = 3 and 1 ▣ (−4) = 2. The answer is the option number.

``check`` compares with every option; o lists the options as (day, month)."""
PARAMS = {'o': ((3, 2), (16, 2), (27, 2), (2, 3), (15, 3))}
ANSWER = 1
VARIANTS = [{'o': ((16, 2), (27, 2), (3, 2), (2, 3), (15, 3))}]


def solve(o=((3, 2), (16, 2), (27, 2), (2, 3), (15, 3))):
    ring = lambda a, b: a ** b - b ** a
    box = lambda a, b: a * b - 2 * (a + b)
    return o.index((ring(4, 1), box(1, -4))) + 1


def check(o=((3, 2), (16, 2), (27, 2), (2, 3), (15, 3))):
    ok = [k for k, (d, m) in enumerate(o, 1) if d + 1 ** 4 == 4 and m == (1 - 2) * (-4 - 2) - 4]
    return ok[0] if len(ok) == 1 else None

