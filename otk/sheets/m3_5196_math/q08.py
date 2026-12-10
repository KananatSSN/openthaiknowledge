"""ข้อ 8 — x/2 − 2/3 < 5x/6 + 3/4 gives −x/3 < 17/12, so x > −17/4 (option 1).

The answer is (op, bound) for x alone on the left. ``solve`` collects terms exactly; ``check`` tests x on a fine grid."""

from fractions import Fraction

PARAMS = {'L': ('1/2', '-2/3'), 'op': '<', 'R': ('5/6', '3/4')}
ANSWER = (">", -4.25)
VARIANTS = [{'R': ('5/6', '1/4')}, {'op': '>='}, {'L': ('1/3', '-2/3')}]


def solve(L=('1/2', '-2/3'), op='<', R=('5/6', '3/4')):
    a = Fraction(L[0]) - Fraction(R[0])
    b = Fraction(R[1]) - Fraction(L[1])
    flip = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}
    assert a != 0
    o = op if a > 0 else flip[op]
    v = b / a
    return (o, int(v) if v.denominator == 1 else float(v))


def check(L=('1/2', '-2/3'), op='<', R=('5/6', '3/4')):
    ops = {"<": lambda u, w: u < w, "<=": lambda u, w: u <= w, ">": lambda u, w: u > w, ">=": lambda u, w: u >= w}
    side = lambda x: (float(Fraction(L[0])) * x + float(Fraction(L[1]))) - (float(Fraction(R[0])) * x + float(Fraction(R[1])))
    g0, g1 = side(0.0), side(1.0)
    root = -g0 / (g1 - g0)
    # which side of the root satisfies the inequality, and is the root itself included?
    right = ops[op](side(root + 1.0), 0.0)
    closed = op in ("<=", ">=")
    o = (">" if right else "<") + ("=" if closed else "")
    for i in range(-400, 401):
        x = root + i / 8 + 1e-3
        assert ops[op](side(x), 0.0) == ops[o](x, root)
    return (o, int(round(root)) if abs(root - round(root)) < 1e-9 else root)
