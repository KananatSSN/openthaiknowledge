"""ข้อ 16 — sin 80° + sin 20° = 2 sin 50° cos 30° = √3 cos 40° and |v⃗ × i⃗| = √(a² + b²) = sin 70° + sin 10° = √3 sin 40°, so
|v⃗|² = 3cos²40° + 3sin²40° = 3.

The answer is |v⃗|² for v⃗ = (sin(θ+u) + sin(θ−u))i⃗ + … with |v⃗ × i⃗| = sin(φ+u) + sin(φ−u). ``solve`` uses
the sum-to-product forms; ``check`` builds v⃗ with a = |v⃗ × i⃗|, b = 0 and computes |v⃗ × i⃗| and |v⃗|² directly."""

import math

PARAMS = {'t1': 50, 't2': 40, 'u': 30}
ANSWER = 3
VARIANTS = [{'u': 45}, {'t1': 20, 't2': 70}, {'t1': 35, 't2': 35, 'u': 60}]


def solve(t1=50, t2=40, u=30):
    k = 2 * math.cos(math.radians(u))
    return (k * math.sin(math.radians(t1))) ** 2 + (k * math.sin(math.radians(t2))) ** 2


def check(t1=50, t2=40, u=30):
    s = lambda d: math.sin(math.radians(d))
    x = s(t1 + u) + s(t1 - u)
    side = s(t2 + u) + s(t2 - u)
    v = (x, side, 0.0)
    cross = (0.0, v[2], -v[1])                       # v × i = (0, v_z, −v_y)
    assert abs(math.hypot(*cross) - side) < 1e-12
    return sum(c * c for c in v)
