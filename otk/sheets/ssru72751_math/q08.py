"""ข้อ 3.2 — not abelian: (1, 2) ∗ (2, 1) = (2 + 1·1, 2·1) = (3, 2) but (2, 1) ∗ (1, 2) = (1 + 2·2, 1·2) = (5, 2).

The answer is the two products for the pair u, v. ``solve`` uses (c + ad, bd) symbolically; ``check`` applies the operation as a
function of pairs.
"""

PARAMS = {"u": (1.0, 2.0), "v": (2.0, 1.0)}
ANSWER = ((3.0, 2.0), (5.0, 2.0))
VARIANTS = [{"u": (0.0, 3.0)}, {"v": (-1.0, 4.0)}, {"u": (2.0, 2.0), "v": (1.0, 0.5)}]


def solve(u=(1.0, 2.0), v=(2.0, 1.0)):
    (a, b), (c, d) = u, v
    return ((c + a * d, b * d), (a + c * b, d * b))


def check(u=(1.0, 2.0), v=(2.0, 1.0)):
    def op(x, y):
        return (y[0] + x[0] * y[1], x[1] * y[1])

    return (op(u, v), op(v, u))
