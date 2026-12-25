"""ข้อ 42 — d = 99, c = 593, b = 2964, a = 5927: each is the largest whole number below the bound.

d < ``top`` and the factors are 2, 5, 6. ``check`` keeps the set of reachable values from d up."""
PARAMS = {'top': 100, 'mult': (2, 5, 6)}
ANSWER = 5927
VARIANTS = [{'top': 10}, {'mult': (3, 5, 6)}, {'top': 50, 'mult': (2, 2, 2)}]


def solve(top, mult):
    p, q, r = mult
    return p * (q * (r * (top - 1) - 1) - 1) - 1


def check(top, mult):
    reach = set(range(1, top))
    for m in reversed(mult):
        high = max(reach)
        reach = {v for v in range(1, m * high) if v < m * high}
    return max(reach)
