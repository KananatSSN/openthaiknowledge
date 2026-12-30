"""ข้อ 17 — 28,200/6. The answer is the option number.

``check`` subtracts the radii; o lists the options."""
PARAMS = {'o': (4500, 4550, 4600, 4620, 4700)}
ANSWER = 5
VARIANTS = [{'o': (4500, 4700, 4600, 4620, 4550)}]


def solve(o=(4500, 4550, 4600, 4620, 4700)):
    return o.index((733200 - 705000) // (2 * 3)) + 1


def check(o=(4500, 4550, 4600, 4620, 4700)):
    r = next(r for r in range(100000, 130000, 10) if 3 * 2 * r == 705000)
    ok = [k for k, w in enumerate(o, 1) if 3 * 2 * (r + w) == 733200]
    return ok[0] if len(ok) == 1 else None

