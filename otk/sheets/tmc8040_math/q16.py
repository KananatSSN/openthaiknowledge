"""ข้อ 16 — 33² + 56² = 65², so A and C are complementary and t = 1.

``check`` uses the law of cosines; c is the side AB."""
PARAMS = {'c': 33}
ANSWER = 't = 1'
VARIANTS = [{'c': 40}]


def solve(c=33):
    # an acute angle B makes t smaller than 1, an obtuse one larger
    gap = c * c + 56 * 56 - 65 * 65
    return 't = 1' if gap == 0 else 't < 1' if gap > 0 else 't > 1'


def check(c=33):
    a = (c * c + 65 * 65 - 56 * 56) / (2 * c * 65)
    b = (56 * 56 + 65 * 65 - c * c) / (2 * 56 * 65)
    t = a * a + b * b
    return 't = 1' if abs(t - 1) < 1e-12 else 't < 1' if t < 1 else 't > 1'
