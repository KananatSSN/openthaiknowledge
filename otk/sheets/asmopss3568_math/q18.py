"""ข้อ 18 — The vertices (6, 0) and (−6, 0) are 4 and 8 from (2, 0): a = 4, b is 5, 6 or 7, c = 8 and d ≥ 9. A = b⁴d²/2 is least for b = 5, d = 10: 31250 = 2·5⁶ has 14 factors.

``check`` counts the meeting points of each circle and lists the factors."""
from math import sqrt

PARAMS = {'h': 2}                               # centre (h, 0)
ANSWER = 14
VARIANTS = [{'h': 3}]


def solve(h=2):
    a, c = 6 - h, 6 + h
    values = [b ** 4 * c ** 3 * d ** 2 // a ** 5 for b in range(a + 1, c) for d in range(c + 1, c + 1 + 2 * a ** 3)
              if b ** 4 * c ** 3 * d ** 2 % a ** 5 == 0]
    n, out, p = min(values), 1, 2
    while n > 1:
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        out, p = out * (k + 1), p + 1
    return out


def check(h=2):
    kinds = {1: [], 2: [], 3: [], 4: []}
    for r in range(1, 60):                      # 25x²/9 − 2hx + h² − 64 = r²
        q, k = 25 / 9, h * h - 64 - r * r
        disc = 4 * h * h - 4 * q * k
        n = 0
        for x in {(2 * h + sqrt(disc)) / 2 / q, (2 * h - sqrt(disc)) / 2 / q} if disc >= 0 else ():
            n += 1 if abs(abs(x) - 6) < 1e-9 else 2 if abs(x) > 6 else 0
        if n:
            kinds[n].append(r)
    least = None
    for a in kinds[1]:
        for b in kinds[2]:
            for c in kinds[3]:
                for d in kinds[4]:
                    top = b ** 4 * c ** 3 * d ** 2
                    if top % a ** 5 == 0 and (least is None or top // a ** 5 < least):
                        least = top // a ** 5
    return sum(least % k == 0 for k in range(1, least + 1))
