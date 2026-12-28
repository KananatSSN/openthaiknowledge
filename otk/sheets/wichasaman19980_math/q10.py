"""ข้อ 10 — The roots are 3 ± i, so a = −6, b = 10 and a + b = 4.

The given root is u + vi. ``check`` substitutes it and separates real and imaginary parts."""

PARAMS = {'u': 3, 'v': -1}
ANSWER = 4
VARIANTS = [{'u': 2, 'v': 3}, {'u': -1, 'v': 2}, {'v': 5}]


def solve(u=3, v=-1):
    return -2 * u + (u * u + v * v)


def check(u=3, v=-1):
    z = complex(u, v)
    a = -(z * z).imag / z.imag
    b = -(z * z).real - a * z.real
    return a + b
