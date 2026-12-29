"""ข้อ 41 — As printed all five are true: both sides of 4 are −24, since a 2 comes out of the first column and another out of the third row. (The key has 4.)

``check`` works everything out."""
PARAMS = {'k': 4}                               # the factor in front of the determinant in 4
ANSWER = 'ไม่มี'
VARIANTS = [{'k': 2}]


def solve(k=4):
    return 'ไม่มี' if k == 2 * 2 else '4'


def check(k=4):
    def mul(p, q):
        return [[sum(x * y for x, y in zip(r, c)) for c in zip(*q)] for r in p]

    def det(m):
        (a, b, c), (d, e, f), (g, h, i) = m
        return a * e * i + b * f * g + c * d * h - c * e * g - b * d * i - a * f * h
    U = [[1, 0, 1], [0, 0, 1], [0, 1, 0]]
    t = (mul([[-1], [2], [4]], [[3]]) == [[-3], [6], [12]],
         [[3 * v for v in r] for r in [[1, -3, 0], [2, 2, 1], [3, 1, 0]]] == [[3, -9, 0], [6, 6, 3], [9, 3, 0]],
         [[3 * v for v in r] for r in U] == [[3, 0, 3], [0, 0, 3], [0, 3, 0]],
         det([[4, 5, 0], [2, 1, 0], [4, 2, 4]]) == k * det([[2, 5, 0], [1, 1, 0], [1, 1, 2]]),
         mul([[-1, 1, 0], [2, 2, 1], [4, 0, 3]], U) == [[-1, 0, 0], [2, 1, 4], [4, 3, 4]])
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
