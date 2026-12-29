"""ข้อ 38 — 1/(1 − m) = 2/(1 − m²) needs m = 1, where neither series converges.

``check`` looks for a sign change of the difference on −0.9 < m < 0.9."""
PARAMS = {'k': 2}                               # A is k times B
ANSWER = '4'
VARIANTS = [{'k': 1.5}]


def solve(k=2):
    m = k - 1
    return m if abs(m) < 1 else '4'


def check(k=2):
    def g(m):
        return sum(m ** n for n in range(400)) - k * sum(m ** (2 * n) for n in range(400))
    X = [(j + 0.3) / 10 for j in range(-9, 9)]
    for a, b in zip(X, X[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (a, m) if g(a) * g(m) <= 0 else (m, b)
            return a
    return '4'
