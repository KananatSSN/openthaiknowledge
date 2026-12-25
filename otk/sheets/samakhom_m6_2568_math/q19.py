"""ข้อ 19 — the inner value √((√x − 3)(√x + 2)) must be at least 3: x − √x − 15 ≥ 0, √x ≥ (1 + √61)/2, x ≥ 19.4, so 20.

``p`` and ``q`` are the 3 and 2. ``check`` puts whole numbers in one after another."""
import math

PARAMS = {'p': 3, 'q': 2}
ANSWER = 20
VARIANTS = [{'q': 1}, {'p': 2, 'q': 1}, {'p': 4, 'q': 1}]


def solve(p, q):
    d = p - q
    s = (d + math.sqrt(d * d + 4 * (p * q + p * p))) / 2
    return math.ceil(s * s - 1e-9)


def check(p, q):
    def works(x):
        v = math.sqrt(x)
        for _ in range(2):
            v = (v - p) * (v + q)
            if v < 0:
                return False
            v = math.sqrt(v)
        return True
    x = 0
    while not works(x):
        x += 1
    return x
