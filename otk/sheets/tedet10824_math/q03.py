"""ข้อ 3 — x⁴ − x² = x²(x − 1)(x + 1). The answer is the option number.

``check`` divides the polynomial by each option; o lists the options by their coefficients."""
PARAMS = {'o': ((1, 0), (1, -1), (1, 1), (1, 0, -1), (1, 0, 1))}
ANSWER = 5
VARIANTS = [{'o': ((1, 0), (1, 0, 1), (1, 1), (1, 0, -1), (1, -1))}]


def solve(o=((1, 0), (1, -1), (1, 1), (1, 0, -1), (1, 0, 1))):
    return next(k for k, p in enumerate(o, 1) if p not in {(1, 0), (1, -1), (1, 1), (1, 0, -1)})


def check(o=((1, 0), (1, -1), (1, 1), (1, 0, -1), (1, 0, 1))):
    bad = []
    for k, p in enumerate(o, 1):
        r = [1, 0, -1, 0, 0]
        while len(r) >= len(p):
            lead = r[0]
            r = [x - lead * y for x, y in zip(r, p + (0,) * (len(r) - len(p)))][1:]
        if any(r):
            bad.append(k)
    return bad[0] if len(bad) == 1 else None

