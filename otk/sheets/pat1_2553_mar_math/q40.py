"""ข้อ 40 — 4 one-digit numbers, 4·4 = 16 with two digits, and 2·4·3 = 24 with three digits that start with 1 or 2: 44.

The digits are 0 to ``m`` and the numbers are below 100·``h``. ``check`` tests every number."""
PARAMS = {'m': 4, 'h': 3}
ANSWER = 44
VARIANTS = [{'h': 2}, {'m': 3}, {'m': 6, 'h': 5}]


def solve(m, h):
    return m + m * m + min(h - 1, m) * m * (m - 1)


def check(m, h):
    return sum(len(set(str(n))) == len(str(n)) and max(str(n)) <= str(m) for n in range(1, 100 * h))
