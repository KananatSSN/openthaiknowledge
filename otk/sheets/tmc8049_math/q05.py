"""ข้อ 5 — y = ((x + 1) − 1)⁴ = x⁴, so a₃ = 0.

``check`` expands the powers and adds the coefficients of x³; s is the 1 in x + 1."""
PARAMS = {'s': 1}
ANSWER = 0
VARIANTS = [{'s': 2}]


def solve(s=1):
    return 4 * (s - 1)


def check(s=1):
    total, power = [0] * 5, [1]
    for c in (1, -4, 6, -4, 1):
        for i, v in enumerate(power):
            total[i] += c * v
        power = [s * a + b for a, b in zip(power + [0], [0] + power)]
    assert total[4] == 1
    return total[3]
