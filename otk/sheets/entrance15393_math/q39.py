"""ข้อ 39 — 80 has z = 1.3, so μ = 67, 54 has z = −1.3 with 10% below it, and exactly 800 lie between.

``check`` counts pupils from the given area."""
PARAMS = {'claim': 800}                         # "more than … pupils"
ANSWER = '4'
VARIANTS = [{'claim': 700}]


def solve(claim=800):
    return '4' if claim >= 800 else 'ไม่มี'


def check(claim=800):
    z = 1.3 if round(1000 * (0.5 + 0.4)) == 900 else None
    mu = 80 - 10 * z
    low = (54 - mu) / 10
    below = round(1000 * (0.5 - 0.4)) if abs(low + z) < 1e-9 else None
    t = (mu < 80, abs(low + 1.3) < 1e-9, below == 100, 900 - below > claim)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
