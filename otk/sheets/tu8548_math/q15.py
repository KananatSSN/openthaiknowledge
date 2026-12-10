"""ข้อ 15 — BD² = 25 + 64 + 40 = 129, and ∠BCD = 60° gives x² − 8x + 64 = 129: BC = 13.

The answer is BC. ``check`` builds the circumcircle and walks to C."""

PARAMS = {'ab': 5, 'ad': 8, 'dc': 8, 'bad': 120.0}
ANSWER = 13.0
VARIANTS = [{'ab': 3}, {'dc': 5}, {'ab': 7, 'ad': 3, 'dc': 5}]
TOL = 1e-6


def solve(ab=5, ad=8, dc=8, bad=120.0):
    import math
    bd2 = ab * ab + ad * ad - 2 * ab * ad * math.cos(math.radians(bad))
    c = math.radians(180 - bad)
    # x^2 - 2 dc cos(c) x + dc^2 - bd2 = 0
    b = -2 * dc * math.cos(c)
    return (-b + math.sqrt(b * b - 4 * (dc * dc - bd2))) / 2


def check(ab=5, ad=8, dc=8, bad=120.0):
    import math
    A = (0.0, 0.0)
    B = (float(ab), 0.0)
    Dp = (ad * math.cos(math.radians(bad)), ad * math.sin(math.radians(bad)))
    # circumcentre of A, B, D
    ax, ay, bx, by, cx, cy = *A, *B, *Dp
    dd = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ox = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / dd
    oy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / dd
    R = math.hypot(ax - ox, ay - oy)
    # C on the circle at chord dc from D, on the arc away from A
    half = 2 * math.asin(dc / (2 * R))
    th = math.atan2(Dp[1] - oy, Dp[0] - ox)
    cands = [(ox + R * math.cos(th + s * half), oy + R * math.sin(th + s * half)) for s in (1, -1)]
    C = max(cands, key=lambda P: math.dist(P, A))
    return math.dist(B, C)
