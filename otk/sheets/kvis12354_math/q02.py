"""ข้อ 2 (KVIS) — √(2 ± √3) = (√6 ± √2)/2, so x = (2 + √3)/(√2 + (√6 + √2)/2) and y = (2 − √3)/(√2 − (√6 − √2)/2); x ≈ 1.1154
and y ≈ 0.2989 sum to √2, so (x + y)² = 2.

The answer is (x + y)² for x = (a + √b)/(√a + √(a + √b)), y = (a − √b)/(√a − √(a − √b)). ``solve`` denests √(a ± √b) =
√((a + c)/2) ± √((a − c)/2) with c = √(a² − b); ``check`` evaluates the nested radicals directly."""

PARAMS = {'a': 2, 'b': 3}
ANSWER = 2
VARIANTS = [{'a': 3, 'b': 5}, {'a': 4, 'b': 7}, {'a': 5, 'b': 21}]
TOL = 1e-9


def solve(a=2, b=3):
    import math
    c = math.isqrt(a * a - b)
    assert c * c == a * a - b
    u, w = math.sqrt((a + c) / 2), math.sqrt((a - c) / 2)
    x = (a + math.sqrt(b)) / (math.sqrt(a) + u + w)
    y = (a - math.sqrt(b)) / (math.sqrt(a) - (u - w))
    v = (x + y) ** 2
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v


def check(a=2, b=3):
    import math
    x = (a + math.sqrt(b)) / (math.sqrt(a) + math.sqrt(a + math.sqrt(b)))
    y = (a - math.sqrt(b)) / (math.sqrt(a) - math.sqrt(a - math.sqrt(b)))
    v = (x + y) ** 2
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
