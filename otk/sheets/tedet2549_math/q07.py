"""ข้อ 7 — The lines at the distance 1 must be cut and those at 2 not. The answer is the option number.

``check`` counts the lines cut for many radii; o lists the options as (lower bound, upper bound, lower bound included)."""
PARAMS = {'o': ((0, 1, 0), (0, 2, 0), (1, 2, 0), (1, 3, 1), (2, 3, 1))}
ANSWER = 3
VARIANTS = [{'o': ((1, 2, 0), (0, 2, 0), (0, 1, 0), (1, 3, 1), (2, 3, 1))}]


def solve(o=((0, 1, 0), (0, 2, 0), (1, 2, 0), (1, 3, 1), (2, 3, 1))):
    return o.index((1, 2, 0)) + 1


def check(o=((0, 1, 0), (0, 2, 0), (1, 2, 0), (1, 3, 1), (2, 3, 1))):
    good = {r for r in range(1, 40) if sum(10 * abs(k) < r for k in range(-4, 5)) == 3}
    ok = [k for k, (a, b, c) in enumerate(o, 1) if {r for r in range(1, 40) if 10 * a < r < 10 * b or (c and r == 10 * a)} <= good]
    return ok[0] if len(ok) == 1 else None

