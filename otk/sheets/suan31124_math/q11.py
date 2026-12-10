"""ข้อ 11 — brand A holds 4/5 × 720 = 576 mL and brand B 585 mL: B has 9 mL more (option 2).

The answer is (brand, extra mL). ``check`` compares volumes by layers."""

from fractions import Fraction

PARAMS = {'a': (6, 8, 15), 'fa': (4, 5), 'b': (5, 9, 13)}
ANSWER = ("B", 9)
VARIANTS = [{'fa': (3, 4)}, {'b': (5, 9, 12)}, {'a': (6, 8, 16)}]


def solve(a=(6, 8, 15), fa=(4, 5), b=(5, 9, 13)):
    va = Fraction(a[0] * a[1] * a[2]) * Fraction(*fa)
    vb = b[0] * b[1] * b[2]
    d = vb - va
    return ("B" if d > 0 else "A", int(abs(d)) if abs(d).denominator == 1 else float(abs(d)))


def check(a=(6, 8, 15), fa=(4, 5), b=(5, 9, 13)):
    va = sum(a[0] * a[1] for _ in range(a[2])) * fa[0] / fa[1]
    vb = sum(b[0] * b[1] for _ in range(b[2]))
    d = vb - va
    return ("B" if d > 0 else "A", int(round(abs(d))) if abs(abs(d) - round(abs(d))) < 1e-9 else abs(d))
