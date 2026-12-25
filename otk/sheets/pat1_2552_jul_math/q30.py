"""ข้อ 30 — the bottom is n²(n + 1)²/4, so k = 4 and A = 2·4 = 8.

2 is ``c``. ``check`` adds the cubes and compares large n."""
PARAMS = {'c': 2}
ANSWER = 8
TOL = 1e-5
VARIANTS = [{'c': 1}, {'c': 5}, {'c': 12}]


def solve(c):
    return 4 * c


def check(c):
    total, at = 0, {}
    for n in range(1, 16001):
        total += n ** 3
        if n in (4000, 8000, 16000):
            at[n] = c * n ** 4 / total
    return 2 * at[16000] - at[8000]
