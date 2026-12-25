"""ข้อ 49 — the middle number is 7; the others add to 50 with the product 49: 1 and 49. The largest is 49.

``product`` and ``total`` are the 343 and 57. ``check`` tries whole numbers."""
import math

PARAMS = {'product': 343, 'total': 57}
ANSWER = 49
VARIANTS = [{'product': 216, 'total': 26}, {'product': 8, 'total': 7}, {'product': 27, 'total': 13}]


def solve(product, total):
    m = round(product ** (1 / 3))
    s = total - m
    return max(m, (s + math.isqrt(s * s - 4 * m * m)) // 2)


def check(product, total):
    out = {max(a, b, total - a - b) for a in range(-100, 101) for b in range(-20, 21)
           if a * b * (total - a - b) == product and b * b == a * (total - a - b)}
    return out.pop() if len(out) == 1 else None
