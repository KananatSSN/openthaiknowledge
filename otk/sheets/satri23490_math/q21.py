"""ข้อ 21 — the pairs are (Tₖ, 5k − 2) with Tₖ the triangular numbers; 91 = T₁₃, so x = 63.

The answer is x. ``check`` extends the pattern term by term."""

PARAMS = {'t': 91}
ANSWER = 63
VARIANTS = [{'t': 55}, {'t': 120}, {'t': 210}]


def solve(t=91):
    import math
    k = (math.isqrt(8 * t + 1) - 1) // 2
    assert k * (k + 1) // 2 == t
    return 5 * k - 2


def check(t=91):
    a, b, k = 1, 3, 1
    while a < t:
        k += 1
        a += k
        b += 5
    return b if a == t else None
