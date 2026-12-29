"""ข้อ 22 — 120° · 17 = 240° after whole turns: the third quadrant.

``check`` multiplies seventeen times."""
PARAMS = {'n': 17}
ANSWER = 3
VARIANTS = [{'n': 16}, {'n': 7}]


def solve(n=17):
    return 120 * n % 360 // 90 + 1


def check(n=17):
    z, p = complex(-1, 3 ** 0.5), 1             # the size does not matter, only the angle
    for _ in range(n):
        p *= z / 2
    return {(True, True): 1, (False, True): 2, (False, False): 3, (True, False): 4}[p.real > 0, p.imag > 0]
