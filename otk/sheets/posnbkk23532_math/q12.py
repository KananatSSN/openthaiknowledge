"""ข้อ 12 — y = (x² − x − 1)/x turns the second equation into (x² − 1)(2x² − x) = 0; x = 0 is excluded, leaving (−1, −1), (1/2, −5/2) and
(1, −1).

The answer is the sorted tuple of rational (x, y) for the constant c in c + x + xy = x². ``solve`` finds rational roots of the reduced
polynomial; ``check`` searches small fractions."""

PARAMS = {'c': 1}
ANSWER = ((-1, -1), (0.5, -2.5), (1, -1))
VARIANTS = [{'c': 2}, {'c': 0}, {'c': -1}]


def solve(c=1):
    from fractions import Fraction as Fr
    # polynomials in x as lists, lowest degree first
    mul = lambda p, q: [sum(p[i] * q[k - i] for i in range(len(p)) if 0 <= k - i < len(q)) for k in range(len(p) + len(q) - 1)]
    add = lambda p, q: [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(max(len(p), len(q)))]
    # x*y = x^2 - x - c ; x(1 + y) = x^2 - c ; x(x + y) = 2x^2 - x - c
    poly = add(mul([-c, 0, 1], [-c, -1, 2]), [-1, 0, 1])      # (x^2 - c)(2x^2 - x - c) + x^2 - 1 = 0
    while poly and poly[-1] == 0:
        poly.pop()
    def divisors(v):
        v = abs(v)
        return [d for d in range(1, v + 1) if v % d == 0] if v else []
    roots = set()
    low = next(i for i, co in enumerate(poly) if co != 0)
    if low:
        roots.add(Fr(0))
    core = poly[low:]
    for p in divisors(core[0]):
        for q in divisors(core[-1]):
            for sg in (1, -1):
                r = Fr(sg * p, q)
                if sum(co * r ** i for i, co in enumerate(core)) == 0:
                    roots.add(r)
    out = []
    for x in sorted(roots):
        if x == 0:
            continue
        y = (x * x - x - c) / x
        out.append(tuple(int(v) if v.denominator == 1 else float(v) for v in (x, y)))
    return tuple(out)


def check(c=1):
    from fractions import Fraction as Fr
    out = set()
    for q in range(1, 13):
        for p in range(-60, 61):
            x = Fr(p, q)
            if x == 0:
                continue
            y = (x * x - x - c) / x
            if c + x + x * y == x * x and x * x * ((1 + y) * (x + y) + 1) == 1:
                out.add((x, y))
    return tuple(tuple(int(v) if v.denominator == 1 else float(v) for v in t) for t in sorted(out))
