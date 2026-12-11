"""ข้อ 14 — |u × v| = 3 = 1·5·sin θ, so sin θ = 3/5 and (obtuse) cos θ = −4/5: u·v = −4. Then
(2u + v)·(u − v) = 2|u|² − u·v − |v|² = 2 + 4 − 25 = −19.

|u| = p, |v| = q, parallelogram area S, angle obtuse. ``check`` builds the two vectors and takes the dot product."""
import math

PARAMS = {'p': 1, 'q': 5, 'S': 3}
ANSWER = -19
TOL = 1e-9
VARIANTS = [{'p': 2, 'q': 3}, {'p': 1, 'q': 1, 'S': 0.6}, {'p': 3, 'q': 4, 'S': 6}]


def solve(p=1, q=5, S=3):
    if S >= p * q:
        return None
    d = -math.sqrt(p * p * q * q - S * S)
    return 2 * p * p - d - q * q


def check(p=1, q=5, S=3):
    theta = math.pi - math.asin(S / (p * q))          # the obtuse angle
    u = (p, 0.0, 0.0)
    v = (q * math.cos(theta), q * math.sin(theta), 0.0)
    cr = abs(u[0] * v[1] - u[1] * v[0])
    assert abs(cr - S) < 1e-9
    a = tuple(2 * x + y for x, y in zip(u, v))
    b = tuple(x - y for x, y in zip(u, v))
    return sum(x * y for x, y in zip(a, b))
