"""ข้อ 14 — |c⃗| = 5 and |a⃗| = 3. a⃗·b⃗ = (25 − 9 − 10)/2 = 3, cos θ = 1/√10, tan θ = 3 (ก); a⃗·c⃗ = −(9 + 3) = −12 (ข): both are right.

``sizes`` are |a⃗ + b⃗|, |b⃗ + c⃗| and |b⃗|²; ``claims`` are 3 and −12. ``check`` turns b⃗ in a plane until the lengths fit."""
import math

PARAMS = {'sizes': (5, 3, 10), 'claims': (3, -12)}
ANSWER = 'กข'
VARIANTS = [{'claims': (3, 12)}, {'sizes': (4, 3, 10)}, {'sizes': (5, 4, 9), 'claims': (1, -16)}]


def solve(sizes, claims):
    c, a, b2 = sizes
    dot = (c * c - a * a - b2) / 2
    tan2 = (a * a * b2 - dot * dot) / (dot * dot) if dot else None
    first = dot != 0 and dot * claims[0] > 0 and abs(tan2 - claims[0] ** 2) < 1e-9
    return ('ก' if first else '') + ('ข' if abs(-a * a - dot - claims[1]) < 1e-9 else '') or 'ไม่มี'


def check(sizes, claims):
    c, a, b2 = sizes
    b = math.sqrt(b2)
    lo, hi = 0.0, math.pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.hypot(a + b * math.cos(t), b * math.sin(t)) > c else (lo, t)
    third = (-a - b * math.cos(lo), -b * math.sin(lo))
    first = abs(math.cos(lo)) > 1e-9 and abs(math.tan(lo) - claims[0]) < 1e-6
    return ('ก' if first else '') + ('ข' if abs(a * third[0] - claims[1]) < 1e-6 else '') or 'ไม่มี'
