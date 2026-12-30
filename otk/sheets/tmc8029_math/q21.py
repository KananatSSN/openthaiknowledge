"""ข้อ 21 — 111² = (c − b)(c + b); the factors nearest to each other are 37 · 333, so c = 185 and b = 148.

``check`` tries the other side; a is the 111."""
from math import isqrt

PARAMS = {'a': 111}
ANSWER = 185
VARIANTS = [{'a': 15}]


def solve(a=111):
    found = []
    for d in range(1, a):
        if a * a % d == 0 and (d + a * a // d) % 2 == 0 and (a * a // d - d) // 2 > a:
            found.append((d + a * a // d) // 2)
    return min(found)


def check(a=111):
    b = a + 1
    while isqrt(a * a + b * b) ** 2 != a * a + b * b:
        b += 1
    return isqrt(a * a + b * b)

