"""ข้อ 13 — n⁴ + 4 = ((n − 1)² + 1)((n + 1)² + 1), so c₉ = 32/√101 and not 32/√111; (2) is true.

``under`` is the 111 and ``e`` the 3 of 1/n³. The answer is ((1), (2)). ``check`` multiplies the terms."""
import math

PARAMS = {'under': 111, 'e': 3}
ANSWER = (False, True)
VARIANTS = [{'under': 101}, {'e': 4}, {'under': 101, 'e': 2}]


def solve(under, e):
    # bₙ² = 2(n² + 1)/((n + 1)² + 1); bₙ/√2 − n/(n + 1) goes down like 1/n³ and stays below it
    return under == (9 + 1) ** 2 + 1, e <= 3


def check(under, e):
    b = c = 1.0
    second, ninth = True, None
    for n in range(1, 301):
        b *= (n * n + 1) / math.sqrt(n ** 4 + 4)
        c *= b if n <= 9 else 1
        if n == 9:
            ninth = c
        second &= b / math.sqrt(2) - n / (n + 1) < 1 / n ** e
    return abs(ninth - 32 / math.sqrt(under)) < 1e-9, second
