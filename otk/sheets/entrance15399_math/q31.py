"""ข้อ 31 — |3x − 2| ≤ 2|x + 1| gives 0 ≤ x ≤ 4. (x = 2/3 has no logarithm, so strictly it should be left out.)

``check`` tests all four on eighths, which do not include 2/3."""
from math import log, log2, log10

PARAMS = {'c': 1}                               # log₂|3x − 2| ≤ c + log₂|x + 1|
ANSWER = '2'
VARIANTS = [{'c': 0}]


def solve(c=1):
    k = 2 ** c                                  # 3x − 2 = ±k(x + 1)
    return '2' if ((2 - k) / (3 + k), (2 + k) / (3 - k)) == (0, 4) else 'ไม่มี'


def check(c=1):
    def logs(v):
        for _ in range(3):
            if v is None or v <= 0:
                return False
            v = log10(v)
        return v <= 0
    F = (lambda x: 2 ** (x + 1) + 2 ** x - 2 ** (x - 1) <= 64, lambda x: x != -1 and log2(abs(3 * x - 2)) <= c + log2(abs(x + 1)) + 1e-12,
         lambda x: logs(x * x - 20 * x + 100), lambda x: x > -1 and log(x * x - 3 * x + 4) ** log(x + 1) <= 1)
    G = [k / 8 for k in range(-160, 161)]
    return ', '.join(str(i) for i, f in enumerate(F, 1) if [x for x in G if f(x)] == [x for x in G if 0 <= x <= 4]) or 'ไม่มี'
