"""ข้อ 21 — ∠ACB = 90° (AB a diameter), so AC² = c² − (a + x)² = b² − x², giving x = (c² − a² − b²)/(2a) (option 4).

The answer is the matching option. The figure is fixed by c, ∠ABC and BD = a. ``solve`` uses BC = c cos B and the cosine rule for b;
``check`` places the points on the circle and measures."""

PARAMS = {'c': 10.0, 'theta': 40.0, 'a': 3.0}
ANSWER = 4
VARIANTS = [{'theta': 30.0}, {'a': 2.0}, {'c': 13.0, 'theta': 55.0}]


def solve(c=10.0, theta=40.0, a=3.0):
    import math
    t = math.radians(theta)
    x = c * math.cos(t) - a
    b = math.sqrt(c * c + a * a - 2 * a * c * math.cos(t))
    opts = [lambda a, b, c: (c * c + a * a + b * b) / (2 * a), lambda a, b, c: (c * c + a * a - b * b) / (2 * a),
            lambda a, b, c: (c * c - a * a + b * b) / (2 * a), lambda a, b, c: (c * c - a * a - b * b) / (2 * a),
            lambda a, b, c: (-c * c + a * a + b * b) / (2 * a)]
    hits = [i + 1 for i, f in enumerate(opts) if abs(f(a, b, c) - x) < 1e-9]
    return hits[0] if len(hits) == 1 else tuple(hits)


def check(c=10.0, theta=40.0, a=3.0):
    import math
    phi = math.pi - 2 * math.radians(theta)
    A, B = (-c / 2, 0.0), (c / 2, 0.0)
    C = (c / 2 * math.cos(phi), c / 2 * math.sin(phi))
    L = math.dist(B, C)
    D = (B[0] + a * (C[0] - B[0]) / L, B[1] + a * (C[1] - B[1]) / L)
    b, x = math.dist(A, D), math.dist(C, D)
    opts = [lambda a, b, c: (c * c + a * a + b * b) / (2 * a), lambda a, b, c: (c * c + a * a - b * b) / (2 * a),
            lambda a, b, c: (c * c - a * a + b * b) / (2 * a), lambda a, b, c: (c * c - a * a - b * b) / (2 * a),
            lambda a, b, c: (-c * c + a * a + b * b) / (2 * a)]
    hits = [i + 1 for i, f in enumerate(opts) if abs(f(a, b, c) - x) < 1e-9]
    return hits[0] if len(hits) == 1 else tuple(hits)
