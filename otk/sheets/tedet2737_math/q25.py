"""ข้อ 25 — Five rounds with 4, 2 and 1 points; Anna was first four times and once third.

``check`` plays all rounds; a and h are the scores of Anna and Adam."""
from itertools import product

PARAMS = {'a': 18, 'h': 8}
ANSWER = 410
VARIANTS = [{'a': 16, 'h': 10}]


def solve(a=18, h=8):
    total, found = a + 9 + h, set()
    for n in range(2, total):
        for x, y, z in product(range(1, total), repeat=3):
            if x > y > z and n * (x + y + z) == total:
                for i in range(n + 1):
                    for j in range(n + 1 - i):
                        if i * x + j * y + (n - i - j) * z == a:
                            for k in range(n + 1 - i):
                                for m in range(n + 1 - j):
                                    if k + m <= n and i + j + k + m >= n and k * x + m * y + (n - k - m) * z == 9:
                                        found.add(100 * i + 10 * j + n - i - j)
    return found.pop() if len(found) == 1 else None


def check(a=18, h=8):
    found = set()
    for n in (2, 3, 4, 5):                       # the points of a round add up to at least 6
        if (a + 9 + h) % n == 0:
            s = (a + 9 + h) // n
            for z in range(1, s):
                for y in range(z + 1, s):
                    x = s - y - z
                    if x > y:
                        now = {(0, 0, 0, 0)}
                        for _ in range(n):
                            now = {(u + p, v + r, code + c, 0) for u, v, code, _ in now for p, r, c in
                                   ((x, y, 100), (x, z, 100), (y, x, 10), (y, z, 10), (z, x, 1), (z, y, 1)) if u + p <= a and v + r <= 9}
                        found |= {code for u, v, code, _ in now if (u, v) == (a, 9)}
    return found.pop() if len(found) == 1 else None

