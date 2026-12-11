"""ข้อ 3 — u⃗ × v⃗ = 0⃗ exactly when v⃗ is parallel to u⃗ = (1, 1, 1); of the options only −i⃗ − j⃗ − k⃗ is.

The answer is the option vector. ``solve`` looks for equal component ratios; ``check`` computes the
cross products."""

PARAMS = {'u': (1, 1, 1), 'options': ((1, 1, -1), (1, -1, 1), (-1, -1, -1), (-1, 1, -1), (-1, -1, 1))}
ANSWER = (-1, -1, -1)
VARIANTS = [{'u': (1, -1, 1), 'options': ((1, 1, 1), (2, -2, 2), (1, 1, -1))},
            {'u': (2, 2, -2), 'options': ((1, 1, -1), (1, -1, 1), (-1, -1, -1))},
            {'u': (0, 1, 2), 'options': ((0, 2, 1), (0, -3, -6), (1, 1, 2))}]


def solve(u=(1, 1, 1), options=PARAMS['options']):
    def parallel(v):
        k = next(vi / ui for ui, vi in zip(u, v) if ui)
        return all(abs(vi - k * ui) < 1e-12 for ui, vi in zip(u, v))
    hits = [v for v in options if parallel(v)]
    return hits[0] if len(hits) == 1 else None


def check(u=(1, 1, 1), options=PARAMS['options']):
    cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    hits = [v for v in options if cross(u, v) == (0, 0, 0)]
    return hits[0] if len(hits) == 1 else None
