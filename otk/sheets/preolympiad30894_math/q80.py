"""ข้อ 80 — △ADE ≅ △BDC (60° + the same angle), so the lines AE and BC cross at 60° and x = 120°.

Sides p and q of the equilateral triangles. ``solve`` uses the turn of 60° about D that takes A to B
and E to C; ``check`` measures."""
import math

PARAMS = {'p': 5, 'q': 3}
ANSWER = 120
VARIANTS = [{'q': 4}, {'p': 7, 'q': 2}, {'p': 6, 'q': 5}]


def solve(p=5, q=3):
    turn = 60                                    # so AE turned by 60° is parallel to BC
    return 180 - turn


def check(p=5, q=3):
    h = math.sqrt(3) / 2
    A, B, C, E = (-p, 0.0), (-p / 2, h * p), (q, 0.0), (q / 2, h * q)       # D at the origin
    a, c = (E[0] - A[0], E[1] - A[1]), (B[0] - C[0], B[1] - C[1])
    s = ((C[0] - A[0]) * c[1] - (C[1] - A[1]) * c[0]) / (a[0] * c[1] - a[1] * c[0])
    F = (A[0] + s * a[0], A[1] + s * a[1])
    m, n = (A[0] - F[0], A[1] - F[1]), (C[0] - F[0], C[1] - F[1])
    return math.degrees(math.acos((m[0] * n[0] + m[1] * n[1]) / math.hypot(*m) / math.hypot(*n)))
