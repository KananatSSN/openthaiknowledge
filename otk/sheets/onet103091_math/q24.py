"""ข้อ 24 — RPQ and ACB are similar with 8 : 6, so QR = 4 and the area is 16.

``check`` uses coordinates; pr is the 8."""
PARAMS = {'pr': 8}
ANSWER = 16
TOL = 1e-09
VARIANTS = [{'pr': 10}]


def solve(pr=8):
    return 9 * (pr / 6) ** 2


def check(pr=8):
    # A = (0, 0), B = (0, 3), C = (6, 0); R lies beyond BC, P on BC with PR parallel to AC
    r = (pr + 1, 2.5)
    p = (r[0] - pr, r[1])
    assert abs(p[1] - (3 - p[0] / 2)) < 1e-9
    q = (r[0], 3 - r[0] / 2)
    return abs((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / 2

