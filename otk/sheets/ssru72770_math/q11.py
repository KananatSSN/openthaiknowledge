"""ข้อ Extra — (A ∪ B)′ = A′ ∪ B′ (a point near which A ∪ B accumulates has A or B accumulating there: if each missed some
neighbourhood, their intersection would miss A ∪ B).

A "show that" item; the answer records the limit points of A ∪ B on the grid −3…3 (step 1/4) for A = (p, q) and B = {c + 1/n}
((p, q, c) = (0, 1, 2)): [p, q] and {c}, i.e. A′ ∪ B′. ``solve`` forms A′ ∪ B′; ``check`` tests each grid point t directly: for
ε = 10⁻³, 10⁻⁶, 10⁻⁹, does A ∪ B meet (t − ε, t + ε) away from t?
"""

from fractions import Fraction

PARAMS = {"p": 0, "q": 1, "c": 2}
ANSWER = (0.0, 0.25, 0.5, 0.75, 1.0, 2.0)
VARIANTS = [{"c": Fraction(1, 2)}, {"p": -1, "q": Fraction(1, 2)}, {"c": -2}]
NOTE = "A 'show that' item; recorded as the limit points of A ∪ B on a grid, for one interval A and one sequence set B."

GRID = [Fraction(i, 4) for i in range(-12, 13)]


def solve(p=0, q=1, c=2):
    return tuple(float(t) for t in GRID if p <= t <= q or t == c)


def check(p=0, q=1, c=2):
    def inU(x):
        if p < x < q:
            return True
        if x > c:
            n = 1 / (x - c)
            return n.denominator == 1
        return False

    def meets(t, eps):
        if inU(t - eps / 2) or inU(t + eps / 2):
            return True
        if t >= c:                                       # B near t: n around 1/(t − c), or large n when t = c
            ns = [int(1 / eps) + 1] if t == c else [m for m in range(max(1, int(1 / (t - c)) - 1), int(1 / (t - c)) + 2)]
            return any(0 < abs(c + Fraction(1, n) - t) < eps for n in ns)
        return False

    return tuple(float(t) for t in GRID if all(meets(t, Fraction(1, 10 ** k)) for k in (3, 6, 9)))
