"""ข้อ 25 — the fraction is sin t + i cos t with t = π/2555, at the angle π/2 − t; 2555 times that is 1277.5π − π, which is i.

``n`` is the 2555. The answer is (real part, imaginary part). ``check`` computes the power."""
import math

PARAMS = {'n': 2555}
ANSWER = (0, 1)
TOL = 1e-6
VARIANTS = [{'n': 2556}, {'n': 2557}, {'n': 2558}]


def solve(n):
    return ((-1, 0), (0, -1), (1, 0), (0, 1))[n % 4]


def check(n):
    t = math.pi / n
    top = complex(1 + math.sin(t), math.cos(t))
    z, power = top / top.conjugate(), 1
    for _ in range(n):
        power *= z
    return power.real, power.imag
