"""ข้อ 38 — m² = 4048 + 2√(2024² − n); m² > 4048 needs m ≥ 64, and m = 64 gives √(2024² − n) = 24, n = 2024² − 576.

The answer is the least m. ``A`` is 2024. ``solve`` steps m and solves for n exactly; ``check`` evaluates the surds for each candidate
n."""

PARAMS = {'A': 2024}
ANSWER = 64
VARIANTS = [{'A': 100}, {'A': 50}, {'A': 1000}]


def solve(A=2024):
    import math
    m = math.isqrt(2 * A)
    while True:
        t2 = m * m - 2 * A
        if t2 >= 0 and t2 % 2 == 0 and t2 // 2 < A and A * A - (t2 // 2) ** 2 >= 1:
            return m
        m += 1


def check(A=2024):
    import math
    for m in range(1, 10 * A):
        for t in range(0, A):
            n = A * A - t * t
            v = math.sqrt(A - math.sqrt(n)) + math.sqrt(A + math.sqrt(n))
            if abs(v - m) < 1e-9:
                return m
    return None
