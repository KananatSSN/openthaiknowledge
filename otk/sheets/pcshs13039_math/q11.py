"""ข้อ 1.11 — cos A = ½ makes A = 60°, so AC = BC/sin 60° = 6√3/(√3/2) = 12.

The answer is AC. ``bc2`` is BC². ``check`` places the right triangle in coordinates."""

PARAMS = {'bc2': 108, 'cosA': (1, 2)}
ANSWER = 12.0
VARIANTS = [{'bc2': 27}, {'cosA': (3, 5)}, {'bc2': 300, 'cosA': (4, 5)}]
TOL = 1e-9


def solve(bc2=108, cosA=(1, 2)):
    import math
    c = cosA[0] / cosA[1]
    return math.sqrt(bc2) / math.sqrt(1 - c * c)


def check(bc2=108, cosA=(1, 2)):
    import math
    A = math.acos(cosA[0] / cosA[1])
    C = (math.sqrt(bc2), 0.0)
    Apt = (0.0, math.sqrt(bc2) / math.tan(A))
    return math.dist(Apt, C)
