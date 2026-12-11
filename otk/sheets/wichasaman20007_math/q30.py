"""ข้อ 30 — the figure: y = f′(x) is the polyline through (0, 1), (1, 0), (2, −1), (3, −1), (4, 0), (5, 1) on
0 ≤ x ≤ 5 (closed dots at those points). (ก) f′ = −1 on (2, 3) only makes f = −x + C, not necessarily −x ✗; (ข) f′ > 0
on (0, 1), so f is not decreasing on (0, 2) ✗; (ค) f′ goes − → + at 4: a relative minimum ✓; (ง) f′ goes + → − at 1:
a relative maximum ✓. Two are right.

``dec`` is the interval claimed in (ข), ``min_at``/``max_at`` the points in (ค)/(ง). ``check`` integrates f′ (with two
different constants) and samples f."""

PARAMS = {'verts': ((0, 1), (1, 0), (2, -1), (3, -1), (4, 0), (5, 1)), 'dec': (0, 2), 'min_at': 4, 'max_at': 1}
ANSWER = 2
VARIANTS = [{'dec': (1, 4)}, {'min_at': 1, 'max_at': 4},
            {'verts': ((0, -1), (1, 0), (2, 1), (3, 0), (4, -1), (5, 0)), 'dec': (3, 5), 'min_at': 1, 'max_at': 3}]


def fp(verts, x):
    for (x0, y0), (x1, y1) in zip(verts, verts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    raise ValueError(x)


def solve(verts=PARAMS['verts'], dec=(0, 2), min_at=4, max_at=1):
    eps = 1e-9
    pts = [dec[0] + eps, dec[1] - eps] + [x for x, _ in verts if dec[0] < x < dec[1]]
    vals = [fp(verts, x) for x in pts]
    ok_dec = all(v <= 0 for v in vals) and not any(a == 0 and b == 0 for a, b in zip(vals, vals[1:]))
    ok_min = fp(verts, min_at) == 0 and fp(verts, min_at - 0.5) < 0 < fp(verts, min_at + 0.5)
    ok_max = fp(verts, max_at) == 0 and fp(verts, max_at - 0.5) > 0 > fp(verts, max_at + 0.5)
    return int(ok_dec) + int(ok_min) + int(ok_max)          # (ก) is never forced


def check(verts=PARAMS['verts'], dec=(0, 2), min_at=4, max_at=1):
    n = 50000
    lo, hi = verts[0][0], verts[-1][0]
    xs = [lo + (hi - lo) * k / n for k in range(n + 1)]
    F = [0.0]
    for a, b in zip(xs, xs[1:]):
        F.append(F[-1] + (fp(verts, a) + fp(verts, b)) * (b - a) / 2)
    fs = [[v + C for v in F] for C in (0.0, 3.0)]
    # (ก): f = −x on (2, 3) for every antiderivative?
    in23 = [i for i, x in enumerate(xs) if 2 < x < 3]
    ka = all(all(abs(f[i] + xs[i]) < 1e-6 for i in in23) for f in fs)
    idx = [i for i, x in enumerate(xs) if dec[0] <= x <= dec[1]]
    kb = all(F[i] < F[j] for i, j in zip(idx[1:], idx))
    near = lambda c: min(range(len(xs)), key=lambda i: abs(xs[i] - c))
    w = n // 100
    i = near(min_at)
    kc = 0 < i < n and F[i] < F[max(0, i - w)] and F[i] < F[min(n, i + w)] \
        and F[i] == min(F[max(0, i - w):min(n, i + w) + 1])
    i = near(max_at)
    kd = 0 < i < n and F[i] > F[max(0, i - w)] and F[i] > F[min(n, i + w)] \
        and F[i] == max(F[max(0, i - w):min(n, i + w) + 1])
    return sum([ka, kb, kc, kd])
