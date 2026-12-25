"""ข้อ 25 — from a₁ on, aₙ₊₁ = aₙ(1 + aₙ²), so 1/aₙ − 1/aₙ₊₁ = aₙ/(1 + aₙ²) and the sum is 1/a₁ = 1/a₀³ = 1000.

``a0`` is the 1/10. ``check`` adds the terms with the running sum of cubes."""
PARAMS = {'a0': 0.1}
ANSWER = 1000
TOL = 1e-5
VARIANTS = [{'a0': 0.2}, {'a0': 0.5}, {'a0': 2}]


def solve(a0):
    return 1 / a0 ** 3


def check(a0):
    cubes, total = a0 ** 3, 0
    while cubes < 1e12:
        a = cubes                                         # aₙ is the sum of the cubes before it
        total += a / (1 + a * a)
        cubes += a ** 3
    return total
