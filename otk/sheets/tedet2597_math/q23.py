"""ข้อ 23 — (2y − 3x)(2x − y) = −6x² + 7xy − 2y².

``check`` computes the area for several sides and solves for the coefficients; m is the factor before the product."""
PARAMS = {'m': 1}
ANSWER = 84
VARIANTS = [{'m': 2}]


def solve(m=1):
    return m ** 3 * -6 * 7 * -2


def check(m=1):
    def area(x, y):
        f = y - x                            # the side of FGHD
        g = x - f                            # the side of GEMN
        return m * (f - g) * g
    # the area is a form of degree two in x and y
    s, t, u = area(4, 7), area(8, 14), area(4, 6)
    assert t == 4 * s
    for a in range(-30, 31):
        for c in range(-30, 31):
            b2 = s - 16 * a - 49 * c
            if b2 % 28 == 0 and u == 16 * a + 24 * (b2 // 28) + 36 * c and area(5, 8) == 25 * a + 40 * (b2 // 28) + 64 * c:
                return a * (b2 // 28) * c
    return None

