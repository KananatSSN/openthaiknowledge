"""ข้อ 25 — The heights add 1 + 1/2 + … + 1/2⁹. The answer is the option number.

``check`` walks along the path; o lists the options as (whole part, sign, exponent)."""
PARAMS = {'o': ((0, 1, 9), (2, 1, 9), (2, 1, 10), (2, -1, 9), (2, -1, 10))}
ANSWER = 4
VARIANTS = [{'o': ((2, -1, 9), (2, 1, 9), (2, 1, 10), (0, 1, 9), (2, -1, 10))}]


def solve(o=((0, 1, 9), (2, 1, 9), (2, 1, 10), (2, -1, 9), (2, -1, 10))):
    return o.index((2, -1, 9)) + 1


def check(o=((0, 1, 9), (2, 1, 9), (2, 1, 10), (2, -1, 9), (2, -1, 10))):
    p, way = 0j, 1 + 1j
    for _ in range(10):
        p += way
        way = complex(-way.real, way.imag) / 2
    ok = [k for k, (w, s, e) in enumerate(o, 1) if abs(w + s / 2 ** e - p.imag) < 1e-12]
    return ok[0] if len(ok) == 1 else None

