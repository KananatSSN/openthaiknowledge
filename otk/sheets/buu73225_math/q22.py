"""ข้อ 22 — กระป๋องปริมาตร V = 80π, ฝาบน/ล่าง p = 0.25 บาท/cm², ผิวข้าง q = 0.05 บาท/cm²: h = V/(πr²),
cost = 2πr²p + 2πr h q = 2πp r² + 2qV/r; cost′ = 0 at r³ = qV/(2πp) = 8: r = 2 cm, h = 20 cm.

The answer is (r, h). ``check`` minimizes the cost by golden-section search.
"""

import math

PARAMS = {"V": 80 * math.pi, "p": 0.25, "q": 0.05}
ANSWER = (2.0, 20.0)
VARIANTS = [{"p": 0.05}, {"V": 500.0}, {"q": 0.1, "p": 0.1}]
TOL = 1e-6


def solve(V=80 * math.pi, p=0.25, q=0.05):
    r = (q * V / (2 * math.pi * p)) ** (1 / 3)
    return (r, V / (math.pi * r * r))


def check(V=80 * math.pi, p=0.25, q=0.05):
    def cost(r):
        return 2 * math.pi * r * r * p + 2 * math.pi * r * (V / (math.pi * r * r)) * q

    lo, hi = 1e-3, 100.0
    g = (math.sqrt(5) - 1) / 2
    for _ in range(300):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if cost(m1) < cost(m2) else (m1, hi)
    r = (lo + hi) / 2
    return (r, V / (math.pi * r * r))
