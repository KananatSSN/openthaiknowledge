"""ข้อ 29 — 0.12 · 10⁷ to 0.6 · 10⁶ is 2.

``check`` computes with the masses and distances themselves; m is the mass 7.35 of the moon."""
PARAMS = {'m': 7.35}
ANSWER = 2
VARIANTS = [{'m': 14.7}]


def solve(m=7.35):
    return round(0.12 * m / 7.35 * 10 / 0.6)


def check(m=7.35):
    moon = m * 1e22 / 3.84e5 ** 3
    sun = 2e30 / 1.5e8 ** 3
    return round(moon / sun)

