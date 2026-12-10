"""ข้อ 33 — g⁻¹ ∘ f⁻¹ = (f ∘ g)⁻¹ = h with h(x) = x³ + 3, so g = f⁻¹ ∘ h⁻¹: g(30) = f⁻¹(3) = 3 and
g′(30) = 1/f′(3) · 1/h′(3) = 1/3 · 1/27 = 1/81.

The answer is g′(at). ``f`` is (2, 2) for f(x) = (x − 2)³ + 2 (= x³ − 6x² + 12x − 6); ``c`` from h(x) = x³ + c. ``solve`` uses the
inverse-function rule; ``check`` builds g by bisection and differentiates numerically."""

PARAMS = {'at': 30, 'c': 3}
ANSWER = 1 / 81
VARIANTS = [{'at': 4}, {'at': 67}, {'at': 128}]
TOL = 1e-7


def solve(at=30, c=3):
    import math
    cbrt = lambda v: math.copysign(abs(v) ** (1 / 3), v)
    u = cbrt(at - c)                                 # h⁻¹(at)
    v = 2 + cbrt(u - 2)                              # f⁻¹(u)
    return 1 / (3 * (v - 2) ** 2) / (3 * u * u)


def check(at=30, c=3):
    f = lambda x: x ** 3 - 6 * x * x + 12 * x - 6
    h = lambda x: x ** 3 + c

    def inv(fn, y):
        lo, hi = -1000.0, 1000.0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if fn(m) < y else (lo, m)
        return lo

    g = lambda y: inv(f, inv(h, y))
    e = 1e-5
    return (g(at + e) - g(at - e)) / (2 * e)
