"""ข้อ 11 — (1 − y)² + 2y² = 3y² − 2y + 1 is least at y = 1/3: 2/3.

``check`` uses the Cauchy inequality (x + y)² ≤ (x² + 2y²)(1 + ½) and confirms equality."""
PARAMS = {'m': 2}                               # x² + m·y²
ANSWER = 2 / 3
VARIANTS = [{'m': 3}]


def solve(m=2):
    y = 1 / (1 + m)
    return (1 - y) ** 2 + m * y * y


def check(m=2):
    bound = 1 / (1 + 1 / m)
    assert min((1 - k / 1200) ** 2 + m * (k / 1200) ** 2 for k in range(1201)) > bound - 1e-12
    x, y = bound, bound / m                     # equality: x : y = m : 1
    assert abs(x + y - 1) < 1e-12
    return x * x + m * y * y
