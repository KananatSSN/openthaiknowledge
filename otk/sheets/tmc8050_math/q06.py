"""ข้อ 6 — y = ((x + 1) − 1)⁵ = x⁵, so a₄ = 0.

``check`` expands the powers and adds the coefficients of x⁴; s is the 1 in x + 1."""
PARAMS = {'s': 1}
ANSWER = 0
VARIANTS = [{'s': 2}]


def solve(s=1):
    return 5 * (s - 1)


def check(s=1):
    total, power = [0] * 6, [1]
    for c in (-1, 5, -10, 10, -5, 1):
        for i, v in enumerate(power):
            total[i] += c * v
        power = [s * a + b for a, b in zip(power + [0], [0] + power)]
    assert total[5] == 1
    return total[4]
