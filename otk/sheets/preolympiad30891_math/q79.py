"""ข้อ 79 — xy and x + y are 35 and 12 (sum 47, product 420), so x = 7, y = 5 and 2x + y = 19.

xy + x + y = s, xy(x + y) = p. ``check`` searches all pairs."""
import math

PARAMS = {'s': 47, 'p': 420}
ANSWER = 19
VARIANTS = [{'s': 23, 'p': 120}, {'s': 19, 'p': 84}, {'s': 29, 'p': 180}]


def solve(s=47, p=420):
    d = math.isqrt(s * s - 4 * p)
    for total, prod in (((s - d) // 2, (s + d) // 2), ((s + d) // 2, (s - d) // 2)):
        disc = total * total - 4 * prod
        if disc > 0 and math.isqrt(disc) ** 2 == disc:
            x = (total + math.isqrt(disc)) // 2
            y = total - x
            if y > 0:
                return 2 * x + y


def check(s=47, p=420):
    found = {2 * x + y for x in range(1, s) for y in range(1, x) if x * y + x + y == s and x * y * (x + y) == p}
    assert len(found) == 1
    return found.pop()
