"""ข้อ 1.17 — (x⁻³y⁻⁴z⁻⁵)²(−x)²(y⁻⁵z⁴) = x⁻⁴y⁻¹³z⁻⁶ = 1/(x⁴y¹³z⁶) (option 1).

The answer is the exponents of (x, y, z). ``check`` evaluates at sample values."""

PARAMS = {'e': (-3, -4, -5), 'k': 2}
ANSWER = (-4, -13, -6)
VARIANTS = [{'k': 3}, {'e': (-1, -2, -3)}, {'e': (2, -4, 1)}]


def solve(e=(-3, -4, -5), k=2):
    return (k * e[0] + 2, k * e[1] - 5, k * e[2] + 4)


def check(e=(-3, -4, -5), k=2):
    import math
    x, y, z = 2.0, 3.0, 5.0
    v = (x ** e[0] * y ** e[1] * z ** e[2]) ** k * (-x) ** 2 * (y ** -5 * z ** 4)
    for ex in range(-60, 61):
        for ey in range(-60, 61):
            rest = v / (x ** ex * y ** ey)
            ez = round(math.log(rest) / math.log(z))
            if abs(rest - z ** ez) < 1e-9 * abs(rest) and ex == k * e[0] + 2:
                return (ex, ey, ez)
    return None
