"""ข้อ 8 — with u = 2ˣ: (u − 3)(u² + u − 5) = 0, so u = (√21 − 1)/2 or 3: a ≈ 0.84 and b ≈ 1.58, choice 2.

``r`` and ``s`` are the 3 and 5: the equation is 8ˣ + (1 − r)4ˣ − (r + s)2ˣ + rs = 0. The answer is (a, b). ``check`` finds the roots by
bisection."""
import math

PARAMS = {'r': 3, 's': 5}
ANSWER = (math.log2((math.sqrt(21) - 1) / 2), math.log2(3))
VARIANTS = [{'r': 4, 's': 3}, {'r': 2, 's': 3}, {'r': 5, 's': 6}]


def solve(r, s):
    return tuple(sorted((math.log2(r), math.log2((math.sqrt(1 + 4 * s) - 1) / 2))))


def check(r, s):
    g = lambda x: 8 ** x - (r - 1) * 4 ** x - (r + s) * 2 ** x + r * s
    xs = [-3.0037 + k / 100 for k in range(700)]
    out = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            out.append(a)
    return tuple(out)
