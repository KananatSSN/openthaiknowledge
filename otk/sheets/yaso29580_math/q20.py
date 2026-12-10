"""ข้อ 1.20 — the sight line rises 6.5 − 1.5 = 5 m over 4 m, so over 4 + 6 = 10 m it rises 12.5 m: the building is 14 m.

The answer is the height for stick distance a, step back b, stick height s and eye height e. ``check`` intersects the line."""

PARAMS = {'a': 6, 'b': 4, 's': 6.5, 'e': 1.5}
ANSWER = 14
VARIANTS = [{'a': 8}, {'s': 4.5}, {'b': 5, 'e': 1.6}]
TOL = 1e-9


def solve(a=6, b=4, s=6.5, e=1.5):
    v = e + (s - e) * (a + b) / b
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(a=6, b=4, s=6.5, e=1.5):
    eye, top = (0.0, e), (b, s)
    x = a + b
    v = eye[1] + (top[1] - eye[1]) / (top[0] - eye[0]) * (x - eye[0])
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
