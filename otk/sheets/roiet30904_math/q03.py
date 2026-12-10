"""ข้อ 3 — DA ∥ EF (D, E right angles), so (3x + 20) + (2x − 25) = 180°, x = 37; AF runs 49° below the horizontal, AB is 74° from AF (25° above),
FG ∥ AB so y = 90° − 25° = 65°, and DC ∥ AB gives z = 25°. Then x + y = 102, y + z = 90 and y − z = 40 hold, but x − y = −28, not 28: option 3
is the false one.

The answer is the false option. ``solve`` chases angles; ``check`` walks direction vectors from the figure's layout.
"""

import math

PARAMS = {"fab": 74.0}
ANSWER = 3
VARIANTS = [{"fab": 80.0}, {"fab": 60.0}, {"fab": 90.0}]


def _false(x, y, z):
    claims = {1: math.isclose(x + y, 102), 2: math.isclose(y + z, 90), 3: math.isclose(x - y, 28), 4: math.isclose(y - z, 40)}
    bad = [k for k, v in claims.items() if not v]
    return bad[0] if len(bad) == 1 else tuple(bad)


def solve(fab=74.0):
    x = (180 + 25 - 20) / 5
    daf = 3 * x + 20
    ab_slope = fab - (180 - daf)                  # AB above the horizontal
    return _false(x, 90 - ab_slope, ab_slope)


def check(fab=74.0):
    for k in range(1, 10000):
        x = k / 100
        if math.isclose((3 * x + 20) + (2 * x - 25), 180):
            break
    h_af = 180 + (3 * x + 20)                    # heading of A→F, measured from A→D (180°)
    h_ab = h_af + fab
    u = (math.cos(math.radians(h_ab)), math.sin(math.radians(h_ab)))
    y = math.degrees(math.acos(u[1]))             # between FB (straight up) and FG ∥ AB
    z = math.degrees(math.acos(u[0]))             # between DC ∥ AB and DA (to the right)
    return _false(x, y, z)
