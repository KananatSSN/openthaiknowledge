"""ข้อ 10 — the tangent–chord angle 80° means arc DA = 160°, arc DC = 62°, so arcs AB = BC = 69°; triangle OBC has base angles
55.5° and 4∠OCB = 222.

The answer is 4∠OCB. ``check`` places the points on a unit circle and measures."""

PARAMS = {'pda': 80.0, 'doc': 62.0}
ANSWER = 222.0
VARIANTS = [{'pda': 70.0}, {'doc': 50.0}, {'pda': 85.0, 'doc': 70.0}]
TOL = 1e-6


def solve(pda=80.0, doc=62.0):
    ab = (360 - 2 * pda - doc) / 2
    return 4 * (180 - ab) / 2


def check(pda=80.0, doc=62.0):
    import math
    pt = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    D = pt(0)
    A = pt(-2 * pda)
    C = pt(doc)
    # B halves the arc from C to A that misses D
    B = pt((doc + (360 - 2 * pda)) / 2)
    # confirm the tangent at D (direction (0, -1)) makes pda with DA
    t = (0.0, -1.0)
    da = (A[0] - D[0], A[1] - D[1])
    assert abs(math.degrees(math.acos((t[0] * da[0] + t[1] * da[1]) / math.hypot(*da))) - pda) < 1e-6
    u, w = (-C[0], -C[1]), (B[0] - C[0], B[1] - C[1])
    return 4 * math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
