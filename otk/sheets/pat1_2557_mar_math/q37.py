"""ข้อ 37 — aₙ = 2 − (n + 2)/2ⁿ, so the fraction is 3(n + 2)/√(n² + 5n + 1) → 3.

The bracket is 2m − m·aₙ (m = 3 as printed) and the root √(qn² + 5n + 1). ``check`` works with whole numbers for a large n."""
import math

PARAMS = {'m': 3, 'q': 1}
ANSWER = 3
TOL = 1e-3
VARIANTS = [{'m': 1}, {'q': 4}, {'m': 7, 'q': 9}]


def solve(m, q):
    return m / math.sqrt(q)


def check(m, q):
    def value(n):
        t = 0                                            # 2ⁿ·aₙ
        for k in range(1, n + 1):
            t = 2 * t + k
        return (2 * m * 2 ** n - m * t) / math.sqrt(q * n * n + 5 * n + 1)
    return 2 * value(4000) - value(2000)
