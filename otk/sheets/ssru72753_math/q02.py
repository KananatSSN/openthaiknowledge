"""ข้อ 1.2 — a ∗ b = 2a + b + K with 1 ∗ 2 = V (V = 5): 2 + 2 + K = 5, K = 1.

The answer is K. ``check`` bisects on K.
"""

PARAMS = {"V": 5.0}
ANSWER = 1.0
VARIANTS = [{"V": 0.0}, {"V": 10.0}, {"V": -3.5}]
TOL = 1e-9


def solve(V=5.0):
    return V - 4


def check(V=5.0):
    lo, hi = -1000.0, 1000.0
    for _ in range(200):
        K = (lo + hi) / 2
        lo, hi = (K, hi) if 2 * 1 + 2 + K < V else (lo, K)
    return (lo + hi) / 2
