"""ข้อ 20 — A gives 6 to C (10, 12, 20); B gives 2 to each (12, 8, 22); C gives 4/11 of 22 back to A: C ends with 14 litres.

The answer is C's water. ``check`` pours step by step with floats."""

from fractions import Fraction

PARAMS = {'a': 16, 'b': 12, 'c': 14, 'f1': (3, 8), 'f2': (1, 3), 'f3': (4, 11)}
ANSWER = 14
VARIANTS = [{'c': 25}, {'f3': (6, 11)}, {'a': 24, 'f1': (1, 4)}]


def solve(a=16, b=12, c=14, f1=(3, 8), f2=(1, 3), f3=(4, 11)):
    A, B, C = Fraction(a), Fraction(b), Fraction(c)
    x = A * Fraction(*f1)
    A, C = A - x, C + x
    y = B * Fraction(*f2)
    A, B, C = A + y / 2, B - y, C + y / 2
    z = C * Fraction(*f3)
    C -= z
    return int(C) if C.denominator == 1 else float(C)


def check(a=16, b=12, c=14, f1=(3, 8), f2=(1, 3), f3=(4, 11)):
    t = {"A": float(a), "B": float(b), "C": float(c)}
    def pour(src, dst, frac):
        amt = t[src] * frac
        t[src] -= amt
        for d in dst:
            t[d] += amt / len(dst)
    pour("A", ["C"], f1[0] / f1[1])
    pour("B", ["A", "C"], f2[0] / f2[1])
    pour("C", ["A"], f3[0] / f3[1])
    v = t["C"]
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
