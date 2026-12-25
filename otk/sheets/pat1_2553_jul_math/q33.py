"""ข้อ 33 — the number is cis 45°, and 45n = 360 first at n = 8.

The angle is ``deg``. ``check`` multiplies until the product is 1."""
import cmath
import math

PARAMS = {'deg': 45}
ANSWER = 8
VARIANTS = [{'deg': 60}, {'deg': 100}, {'deg': 135}]


def solve(deg):
    return 360 // math.gcd(360, deg)


def check(deg):
    z = cmath.rect(1, math.radians(deg))
    n, w = 1, z
    while abs(w - 1) > 1e-9:
        n, w = n + 1, w * z
    return n
