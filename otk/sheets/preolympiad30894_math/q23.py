"""ข้อ 23 — √3 + √2 + (√5 + √3)/2 = (2√2 + 3√3 + √5)/2.

1/(√q − √p) + 1/(√r − √q). ``check`` divides the decimals."""
import math

PARAMS = {'p': 2, 'q': 3, 'r': 5}
ANSWER = (2 * math.sqrt(2) + 3 * math.sqrt(3) + math.sqrt(5)) / 2
VARIANTS = [{'r': 7}, {'p': 1}, {'p': 5, 'q': 7, 'r': 10}]


def solve(p=2, q=3, r=5):
    a, b, c = map(math.sqrt, (p, q, r))
    return (b + a) / (q - p) + (c + b) / (r - q)


def check(p=2, q=3, r=5):
    return 1 / (q ** 0.5 - p ** 0.5) + 1 / (r ** 0.5 - q ** 0.5)
