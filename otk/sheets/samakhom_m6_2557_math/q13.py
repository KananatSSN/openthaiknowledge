"""ข้อ 13 — A/2 + B/2 < 22.5°, so the product lies between 4 and (2 + tan 11.25°)² ≈ 4.84: in (4, 5).

``deg`` is the 135° below C. The answer lists the choices that hold all values. ``check`` samples triangles."""
import math

PARAMS = {'deg': 135}
ANSWER = (1,)
VARIANTS = [{'deg': 150}, {'deg': 120}, {'deg': 90}]


def solve(deg):
    half = math.radians(180 - deg) / 2
    top = max(4 + 2 * math.tan(half), (2 + math.tan(half / 2)) ** 2)
    return (1,) if top <= 5 else ()


def check(deg):
    room = 180 - deg
    values = []
    for i in range(1, 100):
        for j in range(1, 100 - i):
            a, b = math.radians(room * i / 100) / 2, math.radians(room * j / 100) / 2
            values.append((2 + math.tan(a)) * (2 + math.tan(b)))
    return tuple(i for i in (1, 2, 3, 4) if all(i + 3 < v < i + 4 for v in values))
