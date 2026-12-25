"""ข้อ 35 — each term is 1/((a + n − 1)(a + n)(a + n + 1)), and the sum is 1/(2a(a + 1)) = 1/312: a = 12 and 144 + 57 = 201.

312 is ``inverse`` and 57 is ``c``. ``check`` adds the printed terms and finds a by bisection."""
import math

PARAMS = {'inverse': 312, 'c': 57}
ANSWER = 201
TOL = 1e-3
VARIANTS = [{'inverse': 60}, {'inverse': 4, 'c': 0}, {'inverse': 220}]


def solve(inverse, c):
    a = (-1 + math.sqrt(1 + 2 * inverse)) / 2
    return a * a + c


def check(inverse, c):
    def part(a, N):
        b = lambda n: (a + n - 1) * (a + n)
        return sum((a + n) / (b(n) * b(n + 1)) for n in range(1, N + 1))
    limit = lambda a: (4 * part(a, 2000) - part(a, 1000)) / 3                    # the tail is about 1/(2N²)
    lo, hi = 0.1, 100.0
    for _ in range(40):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if limit(a) > 1 / inverse else (lo, a)
    return lo * lo + c
