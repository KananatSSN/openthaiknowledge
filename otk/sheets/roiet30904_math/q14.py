"""ข้อ 14 — an n-gon with 35 diagonals: n(n − 3)/2 = 35, n = 10, angle sum 1440°.

The answer is the angle sum. ``check`` counts the pairs of non-adjacent vertices."""

PARAMS = {'diags': 35}
ANSWER = 1440
VARIANTS = [{'diags': 5}, {'diags': 20}, {'diags': 54}]


def solve(diags=35):
    n = int((3 + (9 + 8 * diags) ** 0.5) / 2)
    return (n - 2) * 180 if n * (n - 3) // 2 == diags else None


def check(diags=35):
    for n in range(3, 1000):
        d = sum(1 for i in range(n) for j in range(i + 1, n) if (j - i) % n not in (1, n - 1))
        if d == diags:
            return (n - 2) * 180
    return None
