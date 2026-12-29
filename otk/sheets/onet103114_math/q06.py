"""ข้อ 6 — Dividing x < y by a negative z turns the sign round, so x/z > y/z; each of the others has a counterexample.

``z_sign`` is the sign of z in option 4 (the paper has z < 0). The answer lists the options that hold.
``check`` tries numbers."""
from itertools import product

PARAMS = {'z_sign': -1}
ANSWER = '4'
VARIANTS = [{'z_sign': 1}]


def solve(z_sign=-1):
    # 1: x = −1, n = 2; 2: x = y = 1; 3: x = −2, y = 1; 5: x = 1, y = 0
    return '4' if z_sign < 0 else 'ไม่มี'


def check(z_sign=-1):
    nums = [-3, -2, -1, 0, 1, 2, 3]
    ok = {1, 2, 3, 4, 5}
    for x, y in product(nums, repeat=2):
        if abs(abs(x) ** 2) ** 0.5 != x:
            ok.discard(1)
        if x >= 0 and y >= 0 and abs((x + y) ** 0.5 - x ** 0.5 - y ** 0.5) > 1e-9:
            ok.discard(2)
        if x < y and not x * x < y * y:
            ok.discard(3)
        if x < y and any(not x / z > y / z for z in nums if z * z_sign > 0):
            ok.discard(4)
        if x * x + y * y > 2 * x * y:
            ok.discard(5)
    return ', '.join(map(str, sorted(ok))) or 'ไม่มี'
