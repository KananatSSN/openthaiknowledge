"""ข้อ 24 — f(1) = 3, f′(1) = 4: 4g + 3g′ = 12 and 3g′ − 4g = 36, so g′ = 8, g = −3 and the sum is 5.

``check`` searches g and g′ and differentiates numerically; u is the first given value."""
PARAMS = {'u': 12}
ANSWER = 5
VARIANTS = [{'u': 36}]


def solve(u=12):
    slope = (u + 36) / 6
    return slope + (u - 36) / 8


def check(u=12):
    def f(x):
        return x * x + 2 * x
    h, found = 1e-4, []
    for i in range(-80, 81):
        for j in range(-80, 81):
            g, s = i / 4, j / 2
            if abs(4 * g + 3 * s - u) > 1:
                continue
            up, down = g + s * h, g - s * h
            product = (f(1 + h) * up - f(1 - h) * down) / (2 * h)
            quotient = (up / f(1 + h) - down / f(1 - h)) / (2 * h)
            if abs(product - u) < 1e-3 and abs(quotient - 4) < 1e-3:
                found.append(g + s)
    assert len(found) == 1
    return found[0]
