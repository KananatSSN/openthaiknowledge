"""ข้อ 1.8 — (x² + ax + b)(x² − ax + b) = x⁴ + (2b − a²)x² + b², so b = 5 and a² = 9: a² + b² = 34.

The answer is a² + b² for x⁴ + c₁x² + c₀. ``check`` searches integer a, b and expands."""

PARAMS = {'c1': 1, 'c0': 25}
ANSWER = 34
VARIANTS = [{'c1': 3, 'c0': 36}, {'c1': 2, 'c0': 9}, {'c1': 4, 'c0': 100}]


def solve(c1=1, c0=25):
    import math
    b = math.isqrt(c0)
    assert b * b == c0
    return (2 * b - c1) + c0


def check(c1=1, c0=25):
    for a in range(1, 100):
        for b in range(1, 100):
            p, q = [b, a, 1], [b, -a, 1]
            prod = [sum(p[i] * q[j] for i in range(3) for j in range(3) if i + j == k) for k in range(5)]
            if prod == [c0, 0, c1, 0, 1]:
                return a * a + b * b
    return None
