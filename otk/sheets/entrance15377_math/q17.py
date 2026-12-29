"""ข้อ 17 — f(t) = 2t + 2 − a and g(x) = x² − 1, so 2a² − a = a² + 20 and a = 5; f(5) = 7.

``check`` tries positive a in halves, reading f off f(2x − 1)."""
PARAMS = {'k': 20}
ANSWER = 7
VARIANTS = [{'k': 6}, {'k': 12}]


def solve(k=20):
    return (1 + (1 + 4 * k) ** 0.5) / 2 + 2


def check(k=20):
    for i in range(1, 200):
        a = i / 2

        def f(t):
            return 4 * ((t + 1) / 2) - a
        if f(a * a - 1) == a * a + k:
            return f(a)
