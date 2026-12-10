"""ข้อ 8 — A = 5⁴⁵ = 125¹⁵, B = 3⁶⁰ = 81¹⁵, C = 11³⁰ = 121¹⁵: B < C < A.

The answer is the order, smallest first. ``solve`` compares exact integers; ``check`` compares logarithms."""

PARAMS = {'A': (5, 45), 'B': (3, 60), 'C': (11, 30)}
ANSWER = "BCA"
VARIANTS = [{'A': (2, 90)}, {'C': (13, 30)}, {'B': (2, 100)}]


def solve(A=(5, 45), B=(3, 60), C=(11, 30)):
    v = {k: b ** e for k, b, e in (("A", *A), ("B", *B), ("C", *C))}
    return "".join(sorted(v, key=v.get))


def check(A=(5, 45), B=(3, 60), C=(11, 30)):
    import math
    v = {k: e * math.log(b) for k, b, e in (("A", *A), ("B", *B), ("C", *C))}
    return "".join(sorted(v, key=v.get))
