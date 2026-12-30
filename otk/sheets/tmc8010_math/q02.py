"""ข้อ 2 — s² + 4s + 20 with s = a + b + 2c = 10 is 160.

``check`` computes with several numbers; s is the 10."""
PARAMS = {'s': 10}
ANSWER = 160
VARIANTS = [{'s': 8}]


def solve(s=10):
    return s * s + 4 * s + 20


def check(s=10):
    values = set()
    for b, c in ((0, 0), (3, -2), (5, 7)):
        a = s - b - 2 * c
        values.add(a * a + b * b + 4 * c * c + 4 * a + 4 * b + 8 * c + 2 * a * b + 4 * b * c + 4 * c * a + 20)
    assert len(values) == 1
    return values.pop()
