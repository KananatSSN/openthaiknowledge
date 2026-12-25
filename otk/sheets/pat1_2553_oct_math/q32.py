"""ข้อ 32 — the product of the 45 sines is √2/2⁴⁵ = 1/2^(44.5), so 4n = 178.

For ``n`` angles they are 90°/(2n) times 1, 3, 5, …. ``check`` multiplies the sines."""
import math

PARAMS = {'n': 45}
ANSWER = 178
VARIANTS = [{'n': 3}, {'n': 9}, {'n': 15}]


def solve(n):
    return 4 * n - 2


def check(n):
    return -4 * math.fsum(math.log2(math.sin(math.radians(k * 45 / n))) for k in range(1, 2 * n, 2))
