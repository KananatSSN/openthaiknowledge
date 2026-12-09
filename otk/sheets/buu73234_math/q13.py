"""ข้อ 13 — กฎสี่เหลี่ยมคางหมู ∫₀¹f, n = 5 (h = 0.2) จากตาราง: 0.2(1.0/2 + 0.8 + 0.6 + 0.6 + 0.8 + 1.0/2) = 0.76.

The answer is the estimate rounded to 2 decimals. ``solve`` uses the composite formula; ``check`` adds the five trapezoids one
by one.
"""

PARAMS = {"fs": (1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2)}
ANSWER = 0.76
VARIANTS = [{"fs": tuple(float(i) for i in range(13))}, {"fs": (2.0,) * 13}, {"fs": tuple((i / 10) ** 2 for i in range(13))}]
TOL = 1e-9


def solve(fs=PARAMS["fs"]):
    ys = fs[0:11:2]                                   # x = 0, 0.2, …, 1.0
    return round(0.2 * (ys[0] / 2 + sum(ys[1:-1]) + ys[-1] / 2), 2)


def check(fs=PARAMS["fs"]):
    total = 0.0
    for i in range(5):
        a, b = fs[2 * i], fs[2 * i + 2]
        total += (a + b) / 2 * 0.2
    return round(total, 2)
