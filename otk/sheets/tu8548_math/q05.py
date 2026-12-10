"""ข้อ 5 — with DE = t and DA = 3t, area ABFE = t(w + t) = 80 and FB² = (w − t)² + 4t² = 208 give t = 4, w = 16; BCGF = 12 × 16 −
80 − 16 = 96.

The answer is BCGF's area. Sides are whole numbers. ``check`` tries every whole rectangle with the shoelace formula."""

PARAMS = {'fb2': 208, 'abfe': 80}
ANSWER = 96
VARIANTS = [{'fb2': 160, 'abfe': 66}, {'fb2': 400, 'abfe': 156}, {'fb2': 52, 'abfe': 20}]
NOTE = 'Variants keep a whole-number rectangle with DE = DA/3.'


def solve(fb2=208, abfe=80):
    for h in range(3, 300, 3):
        t = h // 3
        if t * t < abfe and abfe % t == 0:
            w = abfe // t - t
            if w > t and (w - t) ** 2 + 4 * t * t == fb2:
                return h * w - abfe - t * t
    return None


def check(fb2=208, abfe=80):
    area = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    for h in range(1, 200):
        for w in range(1, 200):
            t = h / 3
            A, B, C = (0, h), (w, h), (w, 0)
            E, G, Fp = (0, t), (t, 0), (t, t)
            if abs((w - t) ** 2 + (h - t) ** 2 - fb2) < 1e-9 and abs(area([A, B, Fp, E]) - abfe) < 1e-9:
                v = area([B, C, G, Fp])
                return int(round(v)) if abs(v - round(v)) < 1e-9 else v
    return None
