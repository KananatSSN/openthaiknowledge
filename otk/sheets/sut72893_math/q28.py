"""ข้อ 28 — "Σ(−1)^{n−1}/nᵖ ลู่เข้าอย่างสัมบูรณ์" สำหรับ p = 1/4, 1/2, 3/4, 1, 2: true iff p > 1 (p-series), so only
option 5. The answer is the tuple of true options. ``check`` tests Σ1/nᵖ by its tail S(2N) − S(N).
"""

PARAMS = {"ps": (0.25, 0.5, 0.75, 1.0, 2.0)}
ANSWER = (5,)
VARIANTS = [{"ps": (1.5, 0.5, 3.0)}, {"ps": (1.0, 0.9)}, {"ps": (2.0, 1.1, 0.2, 4.0)}]


def solve(ps=(0.25, 0.5, 0.75, 1.0, 2.0)):
    return tuple(i for i, p in enumerate(ps, start=1) if p > 1)


def check(ps=(0.25, 0.5, 0.75, 1.0, 2.0)):
    n = 200000
    return tuple(i for i, p in enumerate(ps, start=1) if sum(k ** -p for k in range(n + 1, 2 * n + 1)) < 0.3)
