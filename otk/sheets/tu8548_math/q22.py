"""ข้อ 22 — y = z and x = 2y², so 2y⁴ = 1250: y = z = 5, x = 50 and the surface is 2(250 + 25 + 250) = 1050 cm².

The answer is the surface area. ``check`` tries whole y."""

PARAMS = {'vol': 1250, 'k': 2}
ANSWER = 1050
VARIANTS = [{'vol': 162}, {'k': 3, 'vol': 243}, {'vol': 512}]


def solve(vol=1250, k=2):
    import math
    y4 = vol // k
    y = math.isqrt(math.isqrt(y4))
    assert k * y ** 4 == vol
    x = k * y * y
    return 2 * (x * y + y * y + y * x)


def check(vol=1250, k=2):
    y = next(y for y in range(1, 1000) if k * y ** 4 == vol)
    x, z = k * y * y, y
    return 2 * (x * y + y * z + z * x)
