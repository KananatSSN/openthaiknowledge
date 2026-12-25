"""ข้อ 29 — with A = B the equation is sin 2A(cos 3A + cos 2A) = 0, so A = 36°, and the sum is 2 cos 36° − 1 = (√5 − 1)/2.

``equal`` names the equal angles; the expression is the same when A, B, C move round, so every pair gives this. ``check`` scans the
triangles."""
import math

PARAMS = {'equal': 'AB'}
ANSWER = (math.sqrt(5) - 1) / 2
VARIANTS = [{'equal': 'BC'}, {'equal': 'CA'}, {'equal': 'any'}]


def solve(equal):
    return 2 * math.cos(math.radians(36)) - 1


def check(equal):
    seen = set()
    for pair in (('AB', 'BC', 'CA') if equal == 'any' else (equal,)):
        def angles(t):
            two, rest = t, math.pi - 2 * t
            return {'AB': (two, two, rest), 'BC': (rest, two, two), 'CA': (two, rest, two)}[pair]

        def total(f, t):
            a, b, c = angles(t)
            return f(2 * a - b) + f(2 * b - c) + f(2 * c - a)
        ts = [math.pi / 2 * (k + 0.37) / 1000 for k in range(1000)]
        for p, q in zip(ts, ts[1:]):
            if total(math.sin, p) * total(math.sin, q) < 0:
                for _ in range(80):
                    m = (p + q) / 2
                    p, q = (m, q) if total(math.sin, m) * total(math.sin, p) > 0 else (p, m)
                seen.add(round(total(math.cos, p), 9))
    return seen.pop() if len(seen) == 1 else None
