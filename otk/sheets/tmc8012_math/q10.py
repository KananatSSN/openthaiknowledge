"""ข้อ 10 — z = 1 − i, so z² + z = −2i + 1 − i = 1 − 3i, in the fourth quadrant.

``check`` divides with conjugates in whole numbers; s is the sign of i in the numerator."""
PARAMS = {'s': 1}
ANSWER = 4
VARIANTS = [{'s': -49}]


def solve(s=1):
    z = complex(7, s) / complex(3, 4)
    w = z * z + z
    return {(True, True): 1, (False, True): 2, (False, False): 3, (True, False): 4}[w.real > 0, w.imag > 0]


def check(s=1):
    # 25z = a + bi
    a, b = 21 + 4 * s, 3 * s - 28
    x, y = a * a - b * b + 25 * a, 2 * a * b + 25 * b
    if x > 0:
        return 1 if y > 0 else 4
    return 2 if y > 0 else 3
