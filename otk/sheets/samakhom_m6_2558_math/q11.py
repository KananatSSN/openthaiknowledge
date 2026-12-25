"""ข้อ 11 — the imaginary parts are ±1/√2, and the real parts then come out ±1/√2: z = −w at 45°. 2z²⁰¹⁵ is at −45°: √2 − √2i.

``n`` is the 2015. The answer is (real part, imaginary part). ``check`` finds the real parts by bisection."""
import cmath
import math

PARAMS = {'n': 2015}
ANSWER = (math.sqrt(2), -math.sqrt(2))
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 11}]


def solve(n):
    size = 2 if n % 2 else 0
    return size * math.cos(math.pi * (n % 8) / 4), size * math.sin(math.pi * (n % 8) / 4)


def check(n):
    r = math.sqrt(2)
    found = []
    for s in (1, -1):
        real = lambda y: y + s * math.sqrt(max((1 - r * y) ** 2 - 2, 0))      # from the second equation
        g = lambda y: r * real(y) + abs(real(y) + y) - 1
        ys = [(1 - r) / r - 0.0013 * k * k / 100 for k in range(600)]
        for a, b in zip(ys, ys[1:]):
            if g(a) * g(b) < 0:
                for _ in range(100):
                    m = (a + b) / 2
                    a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
                found.append((real(a), a))
    assert len(found) == 1
    z, w = complex(found[0][0], 1 / r), complex(found[0][1], -1 / r)
    power = lambda v: cmath.rect(abs(v) ** n, n * cmath.phase(v))
    v = power(z) - power(w)
    return v.real, v.imag
