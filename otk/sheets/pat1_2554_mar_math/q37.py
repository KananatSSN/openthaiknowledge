"""ข้อ 37 — det A = (cos 10° − √3 sin 10°)/(sin 10° cos 10°) = 4. B + C = [1 sin 40°; sin 80° sin² 40° + sin² 80°], with the determinant sin² 60° = ¾. The
product is 3.

3 under the root is ``t2``. ``check`` multiplies the matrices."""
import math

PARAMS = {'t2': 3}
ANSWER = 3
VARIANTS = [{'t2': 0}, {'t2': 1}, {'t2': 12}]


def solve(t2):
    t = math.radians(10)
    return (math.cos(t) - math.sqrt(t2) * math.sin(t)) / (math.sin(2 * t) / 2) * 0.75


def check(t2):
    c, s = (lambda d: math.cos(math.radians(d))), (lambda d: math.sin(math.radians(d)))
    A = ((1 / s(10), math.sqrt(t2)), (1 / c(10), 1))
    M = ((c(70) ** 2 + c(20) ** 2, s(40)), (s(80), c(50) ** 2 + c(10) ** 2))
    P = [[sum(A[i][k] * M[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    return P[0][0] * P[1][1] - P[0][1] * P[1][0]
