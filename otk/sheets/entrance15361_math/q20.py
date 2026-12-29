"""ข้อ 20 — M₁₁ = a² + 1 = 5 and M₃₃ = a² + a − 2 = 0 leave a = −2; then det A = −9 and C₁₃ = 3.

``check`` works out both minors and the determinant for every whole a."""
PARAMS = {'det': 11, 'c13': -1}
ANSWER = 'ไม่มี'
VARIANTS = [{'det': -9}, {'det': -9, 'c13': 3}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(det=11, c13=-1):
    a, = {2, -2} & {-2, 1}
    value = a * (a * a + 1) - (a - 2) * (-a - 1) - (1 - a)
    return _label(value == det, 1 - a == c13)


def check(det=11, c13=-1):
    for a in range(-20, 21):
        A = [[a, a - 2, -1], [-1, a, 1], [1, -1, a]]
        if A[1][1] * A[2][2] - A[1][2] * A[2][1] == 5 and A[0][0] * A[1][1] - A[0][1] * A[1][0] == 0:
            d = sum(A[0][i] * A[1][(i + 1) % 3] * A[2][(i + 2) % 3] - A[0][i] * A[1][(i + 2) % 3] * A[2][(i + 1) % 3]
                    for i in range(3))
            return _label(d == det, A[1][0] * A[2][1] - A[1][1] * A[2][0] == c13)
