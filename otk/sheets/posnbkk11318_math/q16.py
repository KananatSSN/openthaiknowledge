"""ข้อ 16 — read from the figure, going round from the top: sides 5, 5, x, 5, y, 30 with angles 120°, 240°, 120°, 120°, 60°, 60° after each;
closing the walk gives x = 15 and y = 20, so the perimeter is 80.

The answer is the perimeter. ``solve`` closes the walk with complex numbers; ``check`` tries integer x and y."""

PARAMS = {'sides': (5, 5, None, 5, None, 30), 'angles': (120, 240, 120, 120, 60, 60)}
ANSWER = 80
VARIANTS = [{'sides': (5, 5, None, 5, None, 40)}, {'sides': (6, 6, None, 6, None, 30)}, {'sides': (4, 5, None, 5, None, 30)}]
TOL = 1e-9
NOTE = "The order of sides and the angles are read from the page's figure."


def solve(sides=(5, 5, None, 5, None, 30), angles=(120, 240, 120, 120, 60, 60)):
    import math
    import numpy as np
    th = 0.0
    M = [[0.0, 0.0], [0.0, 0.0]]
    rhs = [0.0, 0.0]
    j = 0
    for s, ang in zip(sides, angles):
        dx, dy = math.cos(math.radians(th)), math.sin(math.radians(th))
        if s is None:
            M[0][j] += dx
            M[1][j] += dy
            j += 1
        else:
            rhs[0] -= s * dx
            rhs[1] -= s * dy
        th += 180 - ang
    x, y = np.linalg.solve(np.array(M), np.array(rhs))
    v = sum(s for s in sides if s) + x + y
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(sides=(5, 5, None, 5, None, 30), angles=(120, 240, 120, 120, 60, 60)):
    import math
    def walk(x, y):
        it = iter((x, y))
        px = py = 0.0
        th = 0.0
        for s, ang in zip(sides, angles):
            L = next(it) if s is None else s
            px += L * math.cos(math.radians(th))
            py += L * math.sin(math.radians(th))
            th += 180 - ang
        return math.hypot(px, py)
    hits = [(x, y) for x in range(1, 100) for y in range(1, 100) if walk(x, y) < 1e-9]
    assert len(hits) == 1
    return sum(s for s in sides if s) + sum(hits[0])
