"""ข้อ 11 — A closed ⇔ A′ ⊆ A (i.e. A = A ∪ A′): a limit point outside a closed A would have a neighbourhood missing A; conversely a point
outside A with A′ ⊆ A is not a limit point, so has such a neighbourhood, and R − A is open.

A proof item; the answer records (closed?, A′ ⊆ A?) for A = [p, q] or a variant interval. ``solve`` reads them off the interval type;
``check`` tests each grid point (step 1/8) outside A for a neighbourhood missing A, and each grid point for being a limit point of A.
"""

from fractions import Fraction

PARAMS = {"p": 0, "q": 1, "kind": "[]"}
ANSWER = (True, True)
VARIANTS = [{"kind": "()"}, {"kind": "[)"}, {"p": -2, "q": 3}]
NOTE = "A proof; recorded as both sides of the equivalence for an interval (they agree)."


def solve(p=0, q=1, kind="[]"):
    c = kind == "[]"
    return (c, c)


def check(p=0, q=1, kind="[]"):
    def inA(x):
        return (p <= x if kind[0] == "[" else p < x) and (x <= q if kind[1] == "]" else x < q)

    pts = [Fraction(k, 8) for k in range(8 * (p - 2), 8 * (q + 2) + 1)]
    eps = [Fraction(1, 10 ** k) for k in (3, 6, 9)]
    closed = all(not inA(t - eps[-1]) and not inA(t + eps[-1]) for t in pts if not inA(t))
    limit_points = [t for t in pts if all(inA(t - e / 2) or inA(t + e / 2) for e in eps)]
    return (closed, all(inA(t) for t in limit_points))
