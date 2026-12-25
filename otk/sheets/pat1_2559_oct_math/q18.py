"""ข้อ 18 — b = sin 15°, c = sin 75°: a² = 1 − bc = 3/4, a = √3/2 (ก). a/sin A = 1, so sin B = b and sin C = c:
sin² B + sin² C = 1 (ข) and sin B + sin C = √6/2 (ค is wrong).

A is in degrees and ``claims`` are the three stated values. ``check`` places the triangle and measures its angles."""
import math

PARAMS = {'A': 60, 'claims': (math.sqrt(3) / 2, 1, math.sqrt(3) / 2)}
ANSWER = 'กข'
VARIANTS = [{'claims': (math.sqrt(3) / 2, 1, math.sqrt(6) / 2)}, {'A': 90, 'claims': (1, 1, 1)}, {'A': 120}]


def solve(A, claims):
    b, c = 1 / (math.sqrt(6) + math.sqrt(2)), 1 / (math.sqrt(6) - math.sqrt(2))
    t = math.radians(A)
    a = math.sqrt(b * b + c * c - 2 * b * c * math.cos(t))
    k = math.sin(t) / a
    facts = (a, k * k * (b * b + c * c), k * (b + c))
    return ''.join(n for n, f, g in zip('กขค', facts, claims) if abs(f - g) < 1e-9) or 'ไม่มี'


def check(A, claims):
    b, c = 1 / (math.sqrt(6) + math.sqrt(2)), 1 / (math.sqrt(6) - math.sqrt(2))
    t = math.radians(A)
    B, C = (c, 0.0), (b * math.cos(t), b * math.sin(t))  # A at the origin
    angle_b = math.atan2(C[1], B[0] - C[0])
    angle_c = math.pi - t - angle_b
    facts = (math.dist(B, C), math.sin(angle_b) ** 2 + math.sin(angle_c) ** 2, math.sin(angle_b) + math.sin(angle_c))
    return ''.join(n for n, f, g in zip('กขค', facts, claims) if abs(f - g) < 1e-9) or 'ไม่มี'
