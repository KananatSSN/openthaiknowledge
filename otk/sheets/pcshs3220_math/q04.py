"""ข้อ 4 — ℓ₁ rises at 65° and ℓ₂ at 45°; angle A, from ℓ₁'s upper ray round the left to ℓ₂'s lower-left ray, is
180 − 65 + 45 = 160°.

The answer is A. The angles are read from the figure as the transcript describes it. ``check`` intersects the lines in coordinates
and measures the turn with atan2."""

PARAMS = {'a1': 65.0, 'a2': 45.0}
ANSWER = 160.0
VARIANTS = [{'a1': 70.0}, {'a2': 30.0}, {'a1': 80.0, 'a2': 50.0}]
TOL = 1e-9


def solve(a1=65.0, a2=45.0):
    return 180 - a1 + a2


def check(a1=65.0, a2=45.0):
    import math
    # ℓ₁ meets PQ (y = 10) at (0, 10); ℓ₂ meets RS (y = 0) at (−8, 0)
    d1 = (math.cos(math.radians(a1)), math.sin(math.radians(a1)))
    d2 = (math.cos(math.radians(a2)), math.sin(math.radians(a2)))
    P1, P2 = (0.0, 10.0), (-8.0, 0.0)
    den = d1[0] * d2[1] - d1[1] * d2[0]
    t = ((P2[0] - P1[0]) * d2[1] - (P2[1] - P1[1]) * d2[0]) / den
    X = (P1[0] + t * d1[0], P1[1] + t * d1[1])
    assert 0 < X[1] < 10
    up1 = math.degrees(math.atan2(d1[1], d1[0]))
    down2 = math.degrees(math.atan2(-d2[1], -d2[0]))
    return (down2 - up1) % 360
