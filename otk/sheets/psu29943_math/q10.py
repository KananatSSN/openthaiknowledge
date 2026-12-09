"""ข้อ 10 — the oil's chord CD = 80 cm at h = 40 cm gives R² = 40² + 40², R = 40√2; the oil's cross-section is
∫₀⁴⁰ 2√(R² − y²) dy = 1600 + 800π cm², and over BE = 200 cm that is 320 + 160π litres.

The answer is the volume in litres. ``solve`` integrates exactly; ``check`` numerically."""

PARAMS = {'h': 40, 'cd': 80, 'length': 200}
ANSWER = 160 * 3.141592653589793 + 320
VARIANTS = [{'h': 30}, {'cd': 60}, {'length': 300, 'h': 20, 'cd': 100}]
TOL = 1e-6


def solve(h=40, cd=80, length=200):
    import math
    R2 = h * h + (cd / 2) ** 2
    R = math.sqrt(R2)
    area = h * math.sqrt(R2 - h * h) + R2 * math.asin(h / R)
    return area * length / 1000


def check(h=40, cd=80, length=200):
    import math
    R2 = h * h + (cd / 2) ** 2
    n = 200000
    dy = h / n
    area = sum(2 * math.sqrt(R2 - ((i + 0.5) * dy) ** 2) * dy for i in range(n))
    return area * length / 1000
