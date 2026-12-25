"""ข้อ 2 — 4ˣ + 2ˣ = 72 gives 2ˣ = 8, x = 3, which lies only in {|2x − 3| ≤ 7}.

``total`` is 72. The answer lists the choices whose set holds the root. ``solve`` tests the printed conditions;
``check`` finds x by bisection and uses the sets solved as intervals."""
import math

PARAMS = {'total': 72}
ANSWER = (1,)
VARIANTS = [{'total': 20}, {'total': 272}, {'total': 6}, {'total': 1056}]


def solve(total):
    x = math.log2((-1 + math.sqrt(1 + 4 * total)) / 2)
    tests = (abs(2 * x - 3) <= 7, abs(3 * x - 2) > 7, x * x + 8 == 6 * x, abs(x - 3) > 1, abs(x + 1) < 3)
    return tuple(i for i, t in enumerate(tests, 1) if t)


def check(total):
    lo, hi = -20.0, 20.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 4 ** m + 2 ** m < total else (lo, m)
    x = round(lo, 9)
    sets = (-2 <= x <= 5, x > 3 or x < -5 / 3, x in (2, 4), x > 4 or x < 2, -4 < x < 2)
    return tuple(i for i, t in enumerate(sets, 1) if t)
