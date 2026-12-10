"""ข้อ 20 — squares of area 3, 12, 27 stacked (27 on the ground, right edges flush), their top-left corners on one side of the tilted square B,
whose lowest corner is on the ground and whose side runs to the top-left corner of the 3; B's other corner touches the wall, making a right
triangle with legs 6√3 (ground) and 3√3 (wall), and A, in that corner, has side 6√3·3√3/(9√3) = 2√3: area 12.

The answer is A's area. ``solve`` uses the slope of the corner line and the inscribed-square formula ab/(a + b); ``check`` places the
corners, turns B's side a quarter turn, and bisects for the square whose upper-right corner lies on B's other side.
"""

import math

PARAMS = {"areas": (3.0, 12.0, 27.0)}
ANSWER = 12.0
VARIANTS = [{"areas": (1.0, 4.0, 9.0)}, {"areas": (2.0, 8.0, 18.0)}, {"areas": (4.0, 9.0, 25.0)}]
TOL = 1e-6
NOTE = "The picture is hand-drawn and cropped; read as the transcriber did (flush right edges, B's far corner on the wall)."


def solve(areas=(3.0, 12.0, 27.0)):
    s1, s2, s3 = (math.sqrt(a) for a in areas)
    m = s2 / (s3 - s2)                            # slope of the line through the top-left corners
    run = s3 + s2 + s1                            # height of the top-left corner of the top square
    side = run * math.sqrt(1 + 1 / (m * m))       # B's side, from the ground to that corner
    ground, wall = side * m / math.sqrt(1 + m * m), side / math.sqrt(1 + m * m)
    a = ground * wall / (ground + wall)
    return a * a


def check(areas=(3.0, 12.0, 27.0)):
    s1, s2, s3 = (math.sqrt(a) for a in areas)
    P3, P2 = (-s3, s3), (-s2, s3 + s2)
    dx, dy = P2[0] - P3[0], P2[1] - P3[1]
    top_y = s3 + s2 + s1
    P1 = (P3[0] + dx * (top_y - P3[1]) / dy, top_y)
    L = (P3[0] - dx * P3[1] / dy, 0.0)
    u = (P1[0] - L[0], P1[1] - L[1])
    W = (L[0] - u[1], L[1] + u[0])                # a quarter turn of B's side about its lowest corner
    wall_x = W[0]

    def below(t):                                 # is the square's upper-right corner under the line L–W?
        x, y = wall_x + t, t
        return (W[0] - L[0]) * (y - L[1]) - (W[1] - L[1]) * (x - L[0]) > 0

    lo, hi = 0.0, abs(L[0] - wall_x)
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if below(mid) else (lo, mid)
    return lo * lo
