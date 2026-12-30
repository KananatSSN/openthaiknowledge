"""ข้อ 23 — f(20) is a multiple of (20 − 13)(20 − 31) = −77, and only 1001 = 13 · 77 fits.

``check`` tests the options with whole-number cofactors; at is the point of evaluation."""
PARAMS = {'at': 20}
ANSWER = 1001
VARIANTS = [{'at': 28}]


def solve(at=20):
    # at 28 the factor is −45, and none of the numbers is a multiple of it
    m = abs((at - 13) * (at - 31))
    return next((v for v in (103, 1001, 2013, 2556, 3113) if v % m == 0), 0)


def check(at=20):
    # f = (x − 13)(x − 31)(ux + w) reaches every multiple already with u = 0
    reached = {(at * at - 44 * at + 403) * (u * at + w) for u in (0, 1) for w in range(-500, 501)}
    good = [v for v in (103, 1001, 2013, 2556, 3113) if v in reached]
    return good[0] if good else 0
