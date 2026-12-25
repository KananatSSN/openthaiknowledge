"""ข้อ 12 — tan 14° + cot 14° = 1/(sin 14° cos 14°) = 2/sin 28°. 2x/(1 + x²) = 4/5 gives x = 2 or ½, both between ⅓ and 3. Both are right.

``angle`` is the 28 and ``hi`` the 3. The answer is (ก, ข). ``check`` evaluates ก and scans x for ข."""
import math

PARAMS = {'angle': 28, 'hi': 3}
ANSWER = (True, True)
VARIANTS = [{'angle': 14}, {'hi': 1}, {'angle': 14, 'hi': 1}]


def solve(angle, hi):
    return angle == 2 * 14, hi > 2


def check(angle, hi):
    r = math.radians
    first = abs(math.tan(r(14)) + math.tan(r(76)) - 2 / math.sin(r(angle))) < 1e-9
    g = lambda x: math.sin(2 * math.atan(x)) - 0.8
    xs = [0.0003 + k / 100 for k in range(5000)]
    roots = [a for a, b in zip(xs, xs[1:]) if g(a) * g(b) < 0]
    return first, len(roots) == 2 and all(1 / 3 < x < hi for x in roots)
