"""ข้อ 46 — The standard deviation is 2.5, so 0.5 more is 1.25 years: 31 years and 3 months.

``check`` steps through the ages by months."""
PARAMS = {'dz': 0.5}
ANSWER = 31.25
VARIANTS = [{'dz': 1}]


def solve(dz=0.5):
    return 30 + dz * 6.25 ** 0.5


def check(dz=0.5):
    mean = 3000 / 120
    z = (30 - mean) / 2.5 + dz
    return next(m / 12 for m in range(1200) if m / 12 >= mean and abs((m / 12 - mean) ** 2 - z * z * 6.25) < 1e-6)
