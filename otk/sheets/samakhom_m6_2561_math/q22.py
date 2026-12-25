"""ข้อ 22 — all coefficients add to 5³·(−1)⁵ = −125; a₀ = −2048, a₁ = 64·5·16 = 5120 and a₁₁ = 1: −125 + 2048 − 5120 − 1 = −3198.

``p`` and ``q`` are the powers 3 and 5. ``check`` multiplies out."""
PARAMS = {'p': 3, 'q': 5}
ANSWER = -3198
VARIANTS = [{'p': 1, 'q': 2}, {'p': 2, 'q': 4}, {'q': 1}]


def solve(p, q):
    return 5 ** p * (-1) ** q - 4 ** p * (-2) ** q - 4 ** p * q * (-2) ** (q - 1) - 1


def check(p, q):
    poly = [1]
    for f in [(4, 0, 1)] * p + [(-2, 1)] * q:
        out = [0] * (len(poly) + len(f) - 1)
        for i, a in enumerate(poly):
            for j, b in enumerate(f):
                out[i + j] += a * b
        poly = out
    return sum(poly[2:-1])
