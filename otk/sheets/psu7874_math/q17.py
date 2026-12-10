"""ข้อ 17 — arccos u = π/2 − arcsin u, so the equation is arcsin u = −arcsin v: u = −v, i.e. x² + 7x + 10 = 0, x = −2 or −5, needing
13 ≤ 2ⁿ and 34 ≤ 2ⁿ: a₄ = a₅ = 1, a₆ = 2, total 4.

The answer is a₁ + … + aₙ. ``top`` is the last n. ``check`` scans x for each n."""

PARAMS = {'top': 6, 'lin': (7, 1), 'c': 9}
ANSWER = 4
VARIANTS = [{'top': 5}, {'top': 8}, {'c': 2}]


def solve(top=6, lin=(7, 1), c=9):
    import math
    p, q = lin
    d = p * p - 4 * (c + q)
    if d < 0:
        return 0
    xs = {(-p + math.sqrt(d)) / 2, (-p - math.sqrt(d)) / 2}
    return sum(1 for n in range(1, top + 1) for x in xs if x * x + c <= 2 ** n and abs(p * x + q) <= 2 ** n)


def check(top=6, lin=(7, 1), c=9):
    import math
    total = 0
    for n in range(1, top + 1):
        def g(x):
            u, v = (x * x + c) / 2 ** n, (p_ * x + q_) / 2 ** n
            if abs(u) > 1 or abs(v) > 1:
                return None
            return math.acos(u) - math.asin(v) - math.pi / 2
        p_, q_ = lin
        xs = [-20.00031 + i * 0.001 for i in range(40001)]
        prev = None
        for x in xs:
            val = g(x)
            if val is not None and abs(val) < 1e-6:
                total += 1
                prev = None
                continue
            if prev is not None and val is not None and (val > 0) != (prev > 0):
                total += 1
            prev = val
    return total
