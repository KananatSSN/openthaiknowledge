"""ข้อ 33 — AC = 15√2 · √2 = 30, and AB is twice AC (30° at B): 60.

``ad2`` is the k of AD = k√2. ``check`` places the corners."""
import math

PARAMS = {'ad2': 15}
ANSWER = 60
VARIANTS = [{'ad2': 10}, {'ad2': 7}, {'ad2': 24}]


def solve(ad2=15):
    return 4 * ad2


def check(ad2=15):
    ad = ad2 * math.sqrt(2)
    a, c = (0.0, ad), (ad * math.tan(math.radians(45)), 0.0)        # D is the origin
    ac = math.dist(a, c)
    cb = ac / math.tan(math.radians(30))
    ux, uy = (c[0] - a[0]) / ac, (c[1] - a[1]) / ac
    b = (c[0] - uy * cb, c[1] + ux * cb)                            # at right angles to AC
    return math.dist(a, b)
