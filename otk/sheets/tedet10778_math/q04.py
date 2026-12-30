"""ข้อ 4 — x + 6 and 8x − 6 add up to 9x. The answer is the option number.

``check`` puts numbers for x; o lists the options as (factor, constant)."""
PARAMS = {'o': ((9, 0), (8, -1), (8, -6), (7, 1), (6, 0))}
ANSWER = 1
VARIANTS = [{'o': ((8, -1), (9, 0), (8, -6), (7, 1), (6, 0))}]


def solve(o=((9, 0), (8, -1), (8, -6), (7, 1), (6, 0))):
    return o.index((4 - 3 - 2 + 10, 3 + 3 - 2 - 4)) + 1


def check(o=((9, 0), (8, -1), (8, -6), (7, 1), (6, 0))):
    total = lambda x: ((4 * x + 3) + (-3 * x + 3)) + (-2 * (x + 1) + (10 * x - 4))
    ok = [k for k, (a, b) in enumerate(o, 1) if all(a * x + b == total(x) for x in range(-3, 4))]
    return ok[0] if len(ok) == 1 else None

