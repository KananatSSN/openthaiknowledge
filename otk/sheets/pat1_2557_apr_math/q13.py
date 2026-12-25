"""ข้อ 13 — ก: cos 2B = 1 − 2 sin A cos A = 1 − sin 2A = 2 cos²(45° + A). ข: squaring gives sin² A = ½, so A = 45°, B = 30° and
sin 450° + cos 300° = 1.5, not 0.5. Only ก.

45° is ``t`` and 0.5 is ``claim``. ``check`` samples ก and solves ข by bisection."""
import math

PARAMS = {'t': 45, 'claim': 0.5}
ANSWER = 'ก'
VARIANTS = [{'claim': 1.5}, {'t': 30}, {'t': 30, 'claim': 1.5}]


def solve(t, claim):
    value = math.sin(math.radians(450)) + math.cos(math.radians(300))
    return ('ก' if t % 180 == 45 else '') + ('ข' if abs(value - claim) < 1e-9 else '') or 'ไม่มี'


def check(t, claim):
    first = True
    for k in range(1, 90):
        A = math.radians(k)
        B = math.asin(math.sqrt(math.sin(A) * math.cos(A)))
        first &= abs(math.cos(2 * B) - 2 * math.cos(math.radians(t) + A) ** 2) < 1e-9
    b_of = lambda A: math.asin(math.sin(A) / math.sqrt(2))
    g = lambda A: math.sqrt(3) / math.cos(b_of(A)) - math.sqrt(2) / math.cos(A)
    lo, hi = 0.0, math.pi / 2 - 1e-9
    assert g(lo) > 0 > g(hi)
    for _ in range(100):
        A = (lo + hi) / 2
        lo, hi = (A, hi) if g(A) > 0 else (lo, A)
    value = math.sin(10 * lo) + math.cos(10 * b_of(lo))
    return ('ก' if first else '') + ('ข' if abs(value - claim) < 1e-6 else '') or 'ไม่มี'
