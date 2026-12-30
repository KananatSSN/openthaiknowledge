"""ข้อ 28 — After six moves the robot is back at P, and 996 = 6 · 166.

``check`` moves step by step; n is the 996."""
PARAMS = {'n': 996}
ANSWER = 1
VARIANTS = [{'n': 997}]


def solve(n=996):
    x, y = 0, -1
    for k in range(n % 6):
        u, v = ((1, 3), (5, 4), (3, -2))[k % 3]
        x, y = 2 * u - x, 2 * v - y
    return x * x + y * y


def check(n=996):
    p = 0 - 1j
    for k in range(n):
        m = (1 + 3j, 5 + 4j, 3 - 2j)[k % 3]
        p = m + (p - m) * -1
    return round(abs(p) ** 2)

