"""ข้อ 19 — tanks 2 × 0.8 × 1, 1.5 × 1 × 0.8 and 1 × 0.5 × 0.4 hold 1.6 + 1.2 + 0.2 = 3 m³; three quarters full: 2.25 m³ (option 2).

The answer is the water's volume. ``check`` works in litres.
"""

PARAMS = {"tanks": ((2.0, 0.8, 1.0), (1.5, 1.0, 0.8), (1.0, 0.5, 0.4)), "fill": (3, 4)}
ANSWER = 2.25
VARIANTS = [{"fill": (1, 2)}, {"tanks": ((1.0, 1.0, 1.0),)}, {"fill": (2, 3)}]
TOL = 1e-9


def solve(tanks=((2.0, 0.8, 1.0), (1.5, 1.0, 0.8), (1.0, 0.5, 0.4)), fill=(3, 4)):
    return sum(a * b * c for a, b, c in tanks) * fill[0] / fill[1]


def check(tanks=((2.0, 0.8, 1.0), (1.5, 1.0, 0.8), (1.0, 0.5, 0.4)), fill=(3, 4)):
    litres = sum(round(a * 10) * round(b * 10) * round(c * 10) for a, b, c in tanks)
    return litres * fill[0] / fill[1] / 1000
