"""ข้อ 23 — each number comes from the next by the same rule, all the way round, so all are equal: 2x² − 2x − 1 = 0 and x = (1 + √3)/2.

``c`` is the 2 of 1/(2x) and ``n`` the 50. ``check`` goes round and round from any start."""
import math

PARAMS = {'c': 2, 'n': 50}
ANSWER = (1 + math.sqrt(3)) / 2
VARIANTS = [{'c': 4}, {'c': 1, 'n': 7}, {'c': 0.5, 'n': 3}]


def solve(c, n):
    return (1 + math.sqrt(1 + 4 / c)) / 2


def check(c, n):
    out = []
    for start in (0.1, 7.0):
        X = [start] * n
        for _ in range(200):
            for k in range(n - 1, -1, -1):
                X[k] = 1 + 1 / (c * X[(k + 1) % n])
        assert max(X) - min(X) < 1e-9
        out.append(X[n // 2])
    return out[0] if abs(out[0] - out[1]) < 1e-9 else None
