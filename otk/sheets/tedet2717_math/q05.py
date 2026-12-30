"""ข้อ 5 — Only three sides, or two sides and the angle between them, settle a triangle.

``check`` looks for two different triangles that agree in the point named; s lists the statements."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'s': ('three sides', 'three angles', 'area', 'perimeter', 'two sides and the angle between')}
ANSWER = 2
VARIANTS = [{'s': ('three angles', 'area', 'perimeter', 'two sides and the angle between')}]


def solve(s=('three sides', 'three angles', 'area', 'perimeter', 'two sides and the angle between')):
    return sum(x in ('three sides', 'two sides and the angle between') for x in s)


def check(s=('three sides', 'three angles', 'area', 'perimeter', 'two sides and the angle between')):
    tri = [(a, b, c) for a in range(1, 10) for b in range(a, 10) for c in range(b, 10) if a + b > c]
    cosine = lambda p, r, far: Fraction(p * p + r * r - far * far, 2 * p * r)
    def facts(t, x):                          # what is known; two sides give one entry for each pair of sides
        a, b, c = t
        if x == 'three sides':
            return {t}
        if x == 'three angles':
            return {tuple(sorted((cosine(a, b, c), cosine(b, c, a), cosine(a, c, b))))}
        if x == 'area':
            return {(a + b + c) * (a + b - c) * (a - b + c) * (b + c - a)}
        if x == 'perimeter':
            return {a + b + c}
        return {(a, b, cosine(a, b, c)), (b, c, cosine(b, c, a)), (a, c, cosine(a, c, b))}
    return sum(not any(facts(t, x) & facts(u, x) for t, u in combinations(tri, 2)) for x in s)

