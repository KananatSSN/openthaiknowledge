"""ข้อ 56 — The fourth derivative of (x² − 2)⁴ is 1680x⁴ − 2880x² + 576, −624 at 1; divided by 4! + 2⁴ = 40 it is −15.6.

``check`` multiplies the polynomial out and differentiates it four times."""
PARAMS = {'x': 1}
ANSWER = -15.6
VARIANTS = [{'x': 2}]


def solve(x=1):
    return (1680 * x ** 4 - 2880 * x ** 2 + 576) / 40


def check(x=1):
    poly = [1]
    for _ in range(4):
        poly = [a - 2 * b for a, b in zip([0, 0] + poly, poly + [0, 0])]
    for _ in range(4):
        poly = [k * c for k, c in enumerate(poly)][1:]
    return sum(c * x ** k for k, c in enumerate(poly)) / (24 + 16)
