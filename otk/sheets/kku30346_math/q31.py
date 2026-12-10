"""ข้อ 31 — rings of radius 5, 10, 15: areas in the ratio 1 : 3 : 5 (inner, middle, outer). Only "inner is less likely than outer and
middle together" holds (option 4).

The answer is the true option. ``solve`` uses the area ratios; ``check`` counts grid points in each ring."""

PARAMS = {'radii': (5, 10, 15)}
ANSWER = 4
VARIANTS = [{'radii': (5, 6, 7)}, {'radii': (10, 12, 13)}, {'radii': (3, 9, 12)}]


def solve(radii=(5, 10, 15)):
    a, b, c = radii
    inner, mid, outer = a * a, b * b - a * a, c * c - b * b
    cl = {1: outer == 2 * inner, 2: inner == 2 * outer, 3: inner > outer + mid, 4: inner < outer + mid}
    hits = [k for k, v in cl.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def check(radii=(5, 10, 15)):
    a, b, c = radii
    n = [0, 0, 0]
    step = c / 400
    for i in range(-400, 401):
        for j in range(-400, 401):
            d = (i * step) ** 2 + (j * step) ** 2
            if d <= a * a:
                n[0] += 1
            elif d <= b * b:
                n[1] += 1
            elif d <= c * c:
                n[2] += 1
    inner, mid, outer = n
    near = lambda u, v: abs(u - v) < 0.02 * max(u, v)
    cl = {1: near(outer, 2 * inner), 2: near(inner, 2 * outer), 3: inner > outer + mid and not near(inner, outer + mid),
          4: inner < outer + mid and not near(inner, outer + mid)}
    hits = [k for k, v in cl.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)
