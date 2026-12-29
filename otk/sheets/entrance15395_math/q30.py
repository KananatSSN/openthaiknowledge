"""ข้อ 30 — (det A)³ = 8, det C = 1/4 and det(ABᵗC) = 8: det B = 8/(2·1/4) = 16 = det(4I).

``check`` builds matrices with these determinants and solves for B."""
PARAMS = {'inv': 4}                             # det(C⁻¹)
ANSWER = '1'
VARIANTS = [{'inv': 64}]


def _pick(b, c):
    return ', '.join(str(i) for i, v in enumerate((16, 256, 8, c ** 3), 1) if abs(v - b) < 1e-9)


def solve(inv=4):
    return _pick(8 / 2 * inv, 1 / inv)


def check(inv=4):
    def mul(p, q):
        return (p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3])

    def det(p):
        return p[0] * p[3] - p[1] * p[2]

    def inverse(p):
        d = det(p)
        return p[3] / d, -p[1] / d, -p[2] / d, p[0] / d
    a, c = (1, 3, 1, 5), (1, 2, 1, 2 + 1 / inv)
    if abs(det([-x for x in mul(a, mul(a, a))]) - 8) > 1e-9 or abs(det(inverse(c)) - inv) > 1e-6:
        return None
    b = mul(inverse(a), mul((-6, 1, 4, -2), inverse(c)))
    return _pick(round(det(b), 6), 1 / inv)
