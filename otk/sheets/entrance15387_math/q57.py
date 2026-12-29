"""ข้อ 57 — the two pieces that the foot of the height from A cuts on BC make up a = 3.

``check`` uses the cosine rule for both angles."""
PARAMS = {'a': 3, 'b': 2.5, 'c': 1}
ANSWER = 3
VARIANTS = [{'a': 2}, {'a': 3.2}]


def solve(a=3, b=2.5, c=1):
    return a


def check(a=3, b=2.5, c=1):
    assert a < b + c and b < a + c
    cos_c, cos_b = (a * a + b * b - c * c) / (2 * a * b), (a * a + c * c - b * b) / (2 * a * c)
    return b * cos_c + c * cos_b
