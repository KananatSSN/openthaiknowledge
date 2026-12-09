"""ข้อ 9 — right isosceles ABC (right angle at B), X inside with AX : BX : CX = 1 : 2 : 3: turning BXC a quarter turn about B gives
XX′ = 2√2·k and AX′ = 3k, and 1 + 8 = 9 makes ∠AXX′ = 90°, so α = ∠AXB = 135° and α/5 = 27.

The answer is α/5. ``solve`` uses the rotation and the law of cosines; ``check`` solves for X in coordinates and measures the angle.
"""

import math

PARAMS = {"r": (1.0, 2.0, 3.0)}
ANSWER = 27.0
VARIANTS = [{"r": (1.0, 1.5, 2.0)}, {"r": (2.0, 2.5, 3.0)}, {"r": (1.0, 1.2, 1.5)}]
TOL = 1e-6
NOTE = "α is read as ∠AXB, as the transcriber did; another reading of the stem would change the answer."


def solve(r=(1.0, 2.0, 3.0)):
    a, b, c = r
    inner = math.degrees(math.acos((a * a + 2 * b * b - c * c) / (2 * a * b * math.sqrt(2))))
    return (45 + inner) / 5


def check(r=(1.0, 2.0, 3.0)):
    a, b, c = r
    # B = (0, 0), A = (1, 0), C = (0, 1); X = (x, y) with AX = ak, BX = bk, CX = ck
    def resid(k2):
        x = (1 + (b * b - a * a) * k2) / 2
        y = (1 + (b * b - c * c) * k2) / 2
        return x * x + y * y - b * b * k2, x, y

    roots = []
    grid = [i / 20000 for i in range(1, 20001)]
    for u, v in zip(grid, grid[1:]):
        if resid(u)[0] * resid(v)[0] <= 0:
            for _ in range(100):
                m = (u + v) / 2
                u, v = (m, v) if resid(u)[0] * resid(m)[0] > 0 else (u, m)
            _, x, y = resid(u)
            if x > 0 and y > 0 and x + y < 1:
                roots.append((x, y))
    x, y = roots[0]
    ux, uy, vx, vy = 1 - x, -y, -x, -y
    return math.degrees(math.acos((ux * vx + uy * vy) / (math.hypot(ux, uy) * math.hypot(vx, vy)))) / 5
