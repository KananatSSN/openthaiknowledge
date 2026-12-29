"""ข้อ 6 — f⁻¹(t) = 2t − 3, so the quotient is (3 − 1)/(3 − 2) = 2.

``check`` finds the inverse values by bisection."""
PARAMS = {'k': 2}                               # f(x) = (x + 3)/k
ANSWER = 2
VARIANTS = [{'k': 5}]


def solve(k=2):
    return k


def check(k=2):
    def inverse(t):
        lo, hi = -100.0, 100.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if (m + 3) / k < t else (lo, m)
        return lo
    return (inverse(abs(3)) - inverse(abs(2))) / (abs(3) - 2)
