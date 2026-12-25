"""ข้อ 5 — √(12 − |x|) runs over [0, 3], so 3 ≤ |x| ≤ 12, and y runs over [−1, 8]. D ∩ R = [3, 8] is not inside (−1, 8), and
D − R = [−12, −3] ∪ (8, 12]. Both are wrong.

12 is ``n`` and 3 is ``s``. ก claims the interval (``low``, ``high``); ข claims (R's top, n]. ``check`` samples x and y."""
from fractions import Fraction

PARAMS = {'n': 12, 's': 3, 'low': -1, 'high': 8}
ANSWER = 'ไม่มี'
VARIANTS = [{'high': 9}, {'n': 2, 's': 2, 'high': 5}, {'n': 6, 's': 2, 'low': 0, 'high': 4}]


def solve(n, s, low, high):
    inner = max(0, n - s * s)                            # inner ≤ |x| ≤ n
    top = s * s - 1
    bottom = -1 if n >= s * s else (s - n ** 0.5) ** 2 - 1                       # the range is [bottom, top]
    left = inner if inner > 1 else bottom
    first = low < left and min(n, top) < high
    return 'ก' if first else 'ไม่มี'                      # x = −n is in D and below R, so ข always fails


def check(n, s, low, high):
    step = Fraction(1, 20)
    grid = [j * step for j in range(-20 * n - 40, 20 * n + 41)]
    far = lambda x: abs(x) <= n and float(n - abs(x)) ** 0.5 <= s + 1e-12
    D = {x for x in grid if far(x)}
    lo_root = max(0.0, s - float(n) ** 0.5)
    R = {y for y in grid if y >= -1 and lo_root - 1e-12 <= float(y + 1) ** 0.5 <= s + 1e-12}
    first = all(low < x < high for x in D & R)
    second = D - R == {x for x in grid if s * s - 1 < x <= n}
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
