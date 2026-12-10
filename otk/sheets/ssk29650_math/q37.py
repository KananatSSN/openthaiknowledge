"""ข้อ 2.2 — the only counting numbers with a² + b² + c² = 200 are 6, 8, 10: 2 × (216 + 512 + 1000) = 3,456.

The answer is twice the sum of cubes (a tuple if several). ``solve`` loops a ≤ b; ``check`` tries every ordered triple."""

PARAMS = {'n': 200}
ANSWER = 3456
VARIANTS = [{'n': 29}, {'n': 50}, {'n': 77}]
NOTE = 'Variants have a single triple (n = 29: 2, 3, 4; 50: 3, 4, 5; 77: 4, 6, 5).'


def solve(n=200):
    import math
    out = set()
    for a in range(1, math.isqrt(n) + 1):
        for b in range(a, math.isqrt(n) + 1):
            r = n - a * a - b * b
            c = math.isqrt(r) if r > 0 else 0
            if c >= b and c * c == r:
                out.add(2 * (a ** 3 + b ** 3 + c ** 3))
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(n=200):
    out = {2 * (a ** 3 + b ** 3 + c ** 3) for a in range(1, 30) for b in range(1, 30) for c in range(1, 30) if a * a + b * b + c * c == n}
    return out.pop() if len(out) == 1 else tuple(sorted(out))
