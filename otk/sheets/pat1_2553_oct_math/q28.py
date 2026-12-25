"""ข้อ 28 — the root needs cos(π√(x² + 7)) = 1, so √(x² + 7) is even and −x² + 7x − 10 = 2: x = 3 (√16 = 4) but not 4 (√23).

7 under the root is ``c``. ``check`` starts from the even values of the root."""
import math

PARAMS = {'c': 7}
ANSWER = 3
VARIANTS = [{'c': 0}, {'c': 20}, {'c': 27}]


def solve(c):
    good = lambda n: n >= 0 and math.isqrt(n) ** 2 == n and math.isqrt(n) % 2 == 0
    return sum(x for x in (3, 4) if good(x * x + c))


def check(c):
    total = 0
    for even in range(0, 40, 2):
        if even * even >= c:
            for x in {math.sqrt(even * even - c), -math.sqrt(even * even - c)}:
                inside = -x * x + 7 * x - 10
                if inside > 0 and abs(math.log2(inside) - 1) < 1e-9:
                    total += x
    return total
