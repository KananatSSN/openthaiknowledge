"""ข้อ 33 — h = f⁻¹ ∘ g is A(x − 1)² + K with A + K = 2 and A/3 + K = 1, so A = 3/2, K = 1/2 and g(1) = 2K + 5 = 6.

f(x) = px + q, h(0) = h0 and ∫₀¹ h = area. ``check`` searches a, b, c of g in halves."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 5, 'h0': 2, 'area': 1}
ANSWER = 6
VARIANTS = [{'h0': 3}, {'q': 1, 'h0': 4, 'area': 2}, {'p': 1, 'h0': 5, 'area': 3}]


def solve(p, q, h0, area):
    K = Fraction(3 * area - h0, 2)
    return p * K + q


def check(p, q, h0, area):
    back = lambda y: Fraction(y - q) / p
    found = []
    c = p * h0 + q
    for i in range(1, 41):
        for j in range(-80, 81):
            a, b = Fraction(i, 2), Fraction(j, 2)
            h = lambda x: back(a * x * x + b * x + c)
            if h(Fraction(1, 2)) == h(Fraction(3, 2)) and (h(0) + 4 * h(Fraction(1, 2)) + h(1)) / 6 == area:
                found.append(a + b + c)
    return found[0] if len(found) == 1 else None
