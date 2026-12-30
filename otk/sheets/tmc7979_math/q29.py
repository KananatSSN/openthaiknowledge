"""ข้อ 29 — d² + e² is 2, 61 or 122; 122 = 1² + 11² with 21 = 1² + 2² + 4² gives the smallest sum 12 + 7 = 19.

``check`` tries the sums from the smallest; n is the 2562."""
from math import isqrt

PARAMS = {'n': 2562}
ANSWER = 19
VARIANTS = [{'n': 210}]


def solve(n=2562):
    best = n
    for d in range(1, isqrt(n) + 1):
        for e in range(d, isqrt(n) + 1):
            if n % (d * d + e * e) == 0:
                m = n // (d * d + e * e)
                for a in range(1, isqrt(m) + 1):
                    for b in range(a, isqrt(m - a * a) + 1):
                        c = isqrt(m - a * a - b * b)
                        if c >= b and a * a + b * b + c * c == m:
                            best = min(best, a + b + c + d + e)
    return best


def check(n=2562):
    for total in range(5, 200):
        for two in range(2, total - 2):
            pairs = {d * d + (two - d) ** 2 for d in range(1, two)}
            three = total - two
            triples = {a * a + b * b + (three - a - b) ** 2 for a in range(1, three) for b in range(1, three - a)}
            if any(n % p == 0 and n // p in triples for p in pairs):
                return total

