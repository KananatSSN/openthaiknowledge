"""ข้อ 20 — The unpainted cubes form an 8 × 8 × 8 block: 1000 − 512 = 488.

``check`` counts the cubes on the surface."""
PARAMS = {'n': 10}
ANSWER = 488
VARIANTS = [{'n': 8}]


def solve(n=10):
    return n ** 3 - (n - 2) ** 3


def check(n=10):
    ends = (0, n - 1)
    return sum(x in ends or y in ends or z in ends for x in range(n) for y in range(n) for z in range(n))
