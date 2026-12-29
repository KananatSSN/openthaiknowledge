"""ข้อ 21 — With the common value k: 2 log_k 3 + 2 log_k 2 − 2 log_k 6 = 0.

``check`` picks k and works out x, y and z."""
from math import log

PARAMS = {'m': 2, 'k': 5}                       # 3^(2x) = 4^y = 6^(−mz) = k
ANSWER = 0
VARIANTS = [{'m': 1}, {'k': 7}]


def solve(m=2, k=5):
    return (2 - m) * log(6) / log(k)


def check(m=2, k=5):
    x, y, z = log(k) / (2 * log(3)), log(k) / log(4), -log(k) / (m * log(6))
    s = 1 / x + 1 / y + 1 / z
    return 0 if abs(s) < 1e-12 else s
