"""ข้อ 2.8 — with R = 2a and chords at y = ±a: the cap above a chord on one side of CD is (2π/3 − √3/2)a², the strip piece outside the
small circle is (√3/2 + π/3 − π/4)a²; two of each give (3π/2)a², 3/8 of the big circle: 37.5%.

The answer is the percentage. The shading is read as the transcript describes it. ``check`` counts grid points with numpy."""

PARAMS = {'a': 1.0}
ANSWER = 37.5
VARIANTS = [{'a': 2.0}, {'a': 0.5}, {'a': 3.0}]
TOL = 0.1


def solve(a=1.0):
    import math
    cap = (2 * math.pi / 3 - math.sqrt(3) / 2) * a * a
    strip = (math.sqrt(3) / 2 + math.pi / 3 - math.pi / 4) * a * a
    return 100 * 2 * (cap + strip) / (math.pi * 4 * a * a)


def check(a=1.0):
    import numpy as np
    R = 2 * a
    g = np.linspace(-R, R, 2401)
    X, Y = np.meshgrid(g, g)
    big = X ** 2 + Y ** 2 <= R * R
    out_small = X ** 2 + Y ** 2 > a * a
    shade = big & (((Y > a) & (X < 0)) | ((Y > 0) & (Y < a) & (X > 0) & out_small) | ((Y < 0) & (Y > -a) & (X < 0) & out_small) | ((Y < -a) & (X > 0)))
    return 100 * shade.sum() / big.sum()
