"""ข้อ 1.33 — the first factor is sin A + cos A, and sin A (sec A − cosec A)/(sin²A − cos²A) = 1/(cos A (sin A + cos A)): the product is
sec A (option 4).

The answer is the option. ``A`` is a sample angle in degrees. ``check`` evaluates each option numerically at several angles."""

PARAMS = {'A': 25.0}
ANSWER = 4
VARIANTS = [{'A': 35.0}, {'A': 55.0}, {'A': 70.0}]


def solve(A=25.0):
    import math
    a = math.radians(A)
    s, c = math.sin(a), math.cos(a)
    v = (s + c) * (1 / (c * (s + c)))
    opts = [c, s, 1 / s, 1 / c]
    hit = [i + 1 for i, o in enumerate(opts) if abs(o - v) < 1e-9]
    return hit[0] if len(hit) == 1 else tuple(hit)


def check(A=25.0):
    import math
    hit = None
    for a_deg in (A, A + 3.7, A - 5.1):
        a = math.radians(a_deg)
        s, c = math.sin(a), math.cos(a)
        v = (s ** 3 + c ** 3) / (1 - s * c) * s * (1 / c - 1 / s) / (s * s - c * c)
        opts = [c, s, 1 / s, 1 / c]
        h = {i + 1 for i, o in enumerate(opts) if abs(o - v) < 1e-9}
        hit = h if hit is None else hit & h
    hit = sorted(hit)
    return hit[0] if len(hit) == 1 else tuple(hit)
