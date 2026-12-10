"""ข้อ 23 — each semicircle (radius 3) has its centre 2√3 from a vertex along its side (so it touches the next side); centres on adjacent
sides are 6 apart: with u = s − 2√3, u² − 2√3u − 24 = 0, u = 4√3, s = 6√3 and the area is (√3/4)·108 = 27√3.

The answer is the triangle's area for diameter d. ``check`` places the centres and finds s by bisection."""

PARAMS = {'d': 6.0}
ANSWER = 46.76537180435969
VARIANTS = [{'d': 2.0}, {'d': 10.0}, {'d': 4.0}]
TOL = 1e-9
NOTE = '27√3 ≈ 46.77. Each semicircle is read as touching the side that meets its own side at the vertex nearer its centre.'


def solve(d=6.0):
    import math
    r = d / 2
    k = 2 * r / math.sqrt(3)           # distance from the vertex to the centre
    u = (k + math.sqrt(k * k + 4 * (4 * r * r - k * k))) / 2
    s = u + k
    return math.sqrt(3) / 4 * s * s


def check(d=6.0):
    import math
    r = d / 2
    def gap(s):
        A, B, C = (0.0, 0.0), (s, 0.0), (s / 2, s * math.sqrt(3) / 2)
        k = r / math.sin(math.radians(60))
        P1 = (A[0] + k, 0.0)
        P2 = (B[0] + (C[0] - B[0]) * k / s, B[1] + (C[1] - B[1]) * k / s)
        return math.dist(P1, P2) - 2 * r
    lo, hi = 2 * r, 100 * r
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if gap(m) < 0 else (lo, m)
    return math.sqrt(3) / 4 * lo * lo
