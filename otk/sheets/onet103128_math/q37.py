"""ข้อ 37 — x + y = 9 from the mean and (x − 4)² + (y − 4)² = 1 from the deviation, so x = 4, y = 5 and y − x = 1.

The deviation divides by n = 7. ``rest`` holds the known values; ``var_sum`` is n·s² = 16. ``check`` tries x and y in quarters."""
import math

REST = (2, 3, 3, 4, 7)
PARAMS = {'rest': REST, 'mean': 4, 'var_sum': 16}
ANSWER = 1
VARIANTS = [{'var_sum': 20}, {'rest': (2, 3, 3, 4, 8), 'var_sum': 22}]


def solve(rest=REST, mean=4, var_sum=16):
    s = 7 * mean - sum(rest)
    squares = var_sum + 7 * mean ** 2 - sum(v * v for v in rest)
    return math.sqrt(max(0, round(2 * squares - s * s, 9)))      # (y − x)² = 2(x² + y²) − (x + y)²


def check(rest=REST, mean=4, var_sum=16):
    for i in range(12, 17):                 # 3 ≤ x ≤ 4
        for j in range(16, 4 * rest[-1] + 1):      # 4 ≤ y ≤ the greatest value
            data = [*rest, i / 4, j / 4]
            if abs(sum(data) / 7 - mean) < 1e-9 and abs(sum((v - mean) ** 2 for v in data) - var_sum) < 1e-9:
                return (j - i) / 4
    raise ValueError('no fit')
