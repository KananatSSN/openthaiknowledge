"""ข้อ 23 — 10 · 11 · 12/6.

``check`` runs the program; m is the 10."""
PARAMS = {'m': 10}
ANSWER = 220
VARIANTS = [{'m': 6}]


def solve(m=10):
    return m * (m + 1) * (m + 2) // 6


def check(m=10):
    n = K = S = 0
    while True:
        n = n + 1
        K = n + K
        S = K + S
        if n == m:
            return S

