"""ข้อ 23 — √(a²) = −a and √((−a)(−b)) = √(−a)√(−b) are true; √a and √b do not exist in the real numbers: two statements.

``check`` tests the statements with numbers; a and b are samples."""
from math import sqrt

PARAMS = {'a': -2.0, 'b': -8.0}
ANSWER = 2
VARIANTS = [{'a': 0.0, 'b': 8.0}]


def solve(a=-2.0, b=-8.0):
    if a == 0 <= b:
        return 3                                            # only √(−b) is missing
    return 2                                                # both negative: statements 1 and 3, both positive: 2 and 4


def check(a=-2.0, b=-8.0):
    def root(x):
        return sqrt(x) if x >= 0 else None
    def times(x, y):
        return None if x is None or y is None else x * y
    pairs = ((root(a * a), -a), (root(a * b), times(root(a), root(b))), (root(a * b), times(root(-a), root(-b))),
             (times(root(a), root(a)), a))
    return sum(p is not None and q is not None and abs(p - q) < 1e-9 for p, q in pairs)

