"""ข้อ 24 — (1 + i)⁴ = −4 and i⁵³ = i: −4/((1 − i/2)(3 + i)) = −8/(7 − i) = −4(7 + i)/25.

``check`` multiplies step by step."""
PARAMS = {'n': 53}
ANSWER = '4'
VARIANTS = [{'n': 55}]
_O = (-(7 + 1j) / 6, (1 - 7j) / 12, 4 * (-1 + 1j) / 5, -4 * (7 + 1j) / 25)


def solve(n=53):
    s = 1 if n % 4 == 1 else -1                 # iⁿ = ±i
    d = (3 + s / 2, 1 - 3 * s / 2)              # (1 − si/2)(3 + i)
    q = d[0] ** 2 + d[1] ** 2
    z = complex(-4 * d[0] / q, 4 * d[1] / q)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o - z) < 1e-9)


def check(n=53):
    p = 1
    for _ in range(n):
        p *= 1j
    z = (1 + 1j) * (1 + 1j) * (1 + 1j) * (1 + 1j) / (1 + 1 / (2 * p)) / (3 + 1j)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o - z) < 1e-9)
