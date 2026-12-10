"""ข้อ 12 — d(n) ≤ 2s(n) is (a − 1)² + (b − 2)² + (c − 1)² ≤ 6; counting digit triples with a ≥ 1 gives 45.

The answer is the count for the bound k (d ≤ k·s). ``solve`` counts lattice points of the completed squares; ``check`` tries every
three-digit n."""

PARAMS = {'k': 2}
ANSWER = 45
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 4}]
NOTE = "The paper's stem prints 'สามหลัก 7' for n; read as n."


def solve(k=2):
    cnt = 0
    for a in range(1, 10):
        for b in range(10):
            for c in range(10):
                # 2 a^2 + ... completed: (a - k/2)^2 + (b - k)^2 + (c - k/2)^2 <= k^2/4 + k^2 + k^2/4
                if (2 * a - k) ** 2 + (2 * b - 2 * k) ** 2 + (2 * c - k) ** 2 <= k * k + 4 * k * k + k * k:
                    cnt += 1
    return cnt


def check(k=2):
    cnt = 0
    for n in range(100, 1000):
        a, b, c = n // 100, n // 10 % 10, n % 10
        cnt += a * a + b * b + c * c <= k * (a + 2 * b + c)
    return cnt
