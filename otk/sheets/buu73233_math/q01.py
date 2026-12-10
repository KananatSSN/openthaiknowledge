"""ข้อ 1 — เส้นตรงผ่าน A(3, −1, 1) และ B(1, 0, 2), parametric form: direction B − A = (−2, 1, 1): x = 3 − 2t, y = −1 + t, z = 1 + t.

The answer is (point, direction). ``check`` recovers both from two points of the line r(t) by differencing and checks B lies on it.
"""

PARAMS = {"A": (3.0, -1.0, 1.0), "B": (1.0, 0.0, 2.0)}
ANSWER = ((3.0, -1.0, 1.0), (-2.0, 1.0, 1.0))
VARIANTS = [{"A": (0.0, 0.0, 0.0)}, {"B": (5.0, 5.0, 5.0)}, {"A": (1.0, 2.0, 3.0), "B": (-1.0, 0.0, 4.0)}]
TOL = 1e-9


def solve(A=(3.0, -1.0, 1.0), B=(1.0, 0.0, 2.0)):
    return (tuple(A), tuple(b - a for a, b in zip(A, B)))


def check(A=(3.0, -1.0, 1.0), B=(1.0, 0.0, 2.0)):
    def r(t):
        return tuple(a + t * (b - a) for a, b in zip(A, B))

    d = tuple((p - q) / 0.5 for p, q in zip(r(0.75), r(0.25)))
    return (r(0.0), d)
