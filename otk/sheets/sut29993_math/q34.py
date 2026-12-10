"""ข้อ 34 — จุดเปลี่ยนเว้า: f″ = 2(q² + p)(3x² + q²)/(x² − q²)³ changes sign only at x = ±q, outside the
domain, so there is none. The answer is (). ``check`` looks for sign changes of second differences.
"""

from ._curve import curvature_sign, grid

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = ()
VARIANTS = [{"p": 3.0}, {"q": 1.0}, {"p": -2.0, "q": 3.0}]


def solve(p=1.0, q=2.0):
    return ()


def check(p=1.0, q=2.0):
    xs = grid(q)
    out = []
    for x1, x2 in zip(xs, xs[1:]):
        if x1 < -q < x2 or x1 < q < x2:
            continue
        if curvature_sign(p, q, x1) * curvature_sign(p, q, x2) < 0:
            out.append(round((x1 + x2) / 2, 3))
    return tuple(out)
