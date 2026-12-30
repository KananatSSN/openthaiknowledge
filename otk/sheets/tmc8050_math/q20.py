"""ข้อ 20 — P is divisible by (x² + 9)(x² − 4x + 5), whose value at 2 is 13: only 1001 = 77 · 13 fits.

``check`` tests the options with whole-number cofactors; at is the point of evaluation."""
PARAMS = {'at': 2}
ANSWER = 1001
VARIANTS = [{'at': 3}]


def solve(at=2):
    m = (at * at + 9) * (at * at - 4 * at + 5)
    fits = [v for v in (103, 1001, 2013, 2556, 3113) if v % m == 0]
    assert len(fits) == 1
    return fits[0]


def check(at=2):
    base = [1]
    for r in (3j, -3j, 2 + 1j, 2 - 1j):
        base = [u - r * v for u, v in zip(base + [0], [0] + base)]
    base = [round(c.real) if isinstance(c, complex) else c for c in base]
    # P = base · (whole constant): any whole cofactor takes a whole value at a whole point
    value = 0
    for c in base:
        value = value * at + c
    reached = {value * k for k in range(-400, 401)}
    found = [v for v in (103, 1001, 2013, 2556, 3113) if v in reached]
    assert len(found) == 1
    return found[0]
