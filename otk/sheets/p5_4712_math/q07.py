"""ข้อ 7 — 180 m³ = 180 × 1,000 = 180,000 litres (option 4).

The answer is the volume in litres. ``check`` counts 1-m³ tanks of 1,000 litres."""

PARAMS = {'m3': 180}
ANSWER = 180000
VARIANTS = [{'m3': 25}, {'m3': 7}, {'m3': 1250}]


def solve(m3=180):
    return m3 * 1000


def check(m3=180):
    return sum(1000 for _ in range(m3))
