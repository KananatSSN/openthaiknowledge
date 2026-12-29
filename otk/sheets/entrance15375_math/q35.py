"""ข้อ 35 — s = x̄/4 and 73.5 = x̄ + 0.2s = 1.05x̄, so x̄ = 70.

``check`` tries every mean in tenths."""
PARAMS = {'cv': 0.25, 'x': 73.5, 'z': 0.2}
ANSWER = 70
VARIANTS = [{'z': -0.2, 'x': 57}, {'cv': 0.5, 'x': 88}]


def solve(cv=0.25, x=73.5, z=0.2):
    return x / (1 + cv * z)


def check(cv=0.25, x=73.5, z=0.2):
    (m,) = [t / 10 for t in range(1, 2000) if abs((x - t / 10) / (cv * t / 10) - z) < 1e-9]
    return m
