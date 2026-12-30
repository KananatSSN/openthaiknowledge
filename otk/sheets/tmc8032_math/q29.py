"""ข้อ 29 — x³ + 6x² + 3x + 2 = 0 has the sum −6 and the real root −2 − ∛3 − ∛9, so z₁ + z₂ = −4 + ∛3 + ∛9 and a + b + c = 8.

``check`` finds the real root by bisection and searches a, b, c; k is the factor 3."""
PARAMS = {'k': 3}
ANSWER = 8
VARIANTS = [{'k': 2}]


def solve(k=3):
    # the real root is (1 + t)/(1 − t) with t³ = k, and (1 − t)(1 + t + t²) = 1 − k
    # k = 3: −2 − t − t²; k = 2: −3 − 2t − 2t² with 2t = ∛(8k), 2t² = ∛(8k²)
    # sum of the roots
    total = -(3 * (1 + k)) // (k - 1)
    m = 2 // (k - 1)
    real = (1 + k) // (1 - k)
    return total - real + m ** 3 * k + m ** 3 * k * k


def check(k=3):
    def g(x):
        return (x - 1) ** 3 - k * (x + 1) ** 3
    lo, hi = -100.0, 0.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) > 0 else (lo, x)
    s = -3 * (1 + k) / (k - 1) - lo
    found = set()
    for a in range(-12, 1):
        for b in range(2, 40):
            c = (s - a - b ** (1 / 3)) ** 3
            if c > 0.5 and abs(c - round(c)) < 1e-8 and round(c ** (1 / 3)) ** 3 != round(c) and round(b ** (1 / 3)) ** 3 != b:
                found.add(a + b + round(c))
    assert len(found) == 1
    return found.pop()
