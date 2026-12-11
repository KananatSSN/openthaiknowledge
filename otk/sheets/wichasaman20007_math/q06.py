"""ข้อ 6 — log₇ 625 = 4 log₇ 5 and log₅ 343 = 3 log₅ 7; the logs are reciprocals, so the product is 12.

(log_p q^m)(log_q p^n). ``check`` multiplies floating-point logarithms."""
import math

PARAMS = {'p': 7, 'q': 5, 'm': 4, 'n': 3}
ANSWER = 12
TOL = 1e-9
VARIANTS = [{'m': 2}, {'p': 2, 'q': 3, 'm': 5, 'n': 2}, {'p': 10, 'q': 4, 'm': 3, 'n': 7}]


def solve(p=7, q=5, m=4, n=3):
    return m * n


def check(p=7, q=5, m=4, n=3):
    return math.log(q ** m) / math.log(p) * math.log(p ** n) / math.log(q)
