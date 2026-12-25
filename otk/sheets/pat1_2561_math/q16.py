"""ข้อ 16 — sin²((A + C)/2) = cos²(B/2) = (1 + cos B)/2, so the sum is (a + b + a cos B + b cos A)/2 = (a + b + c)/2 = 30.

``check`` measures the angles of several triangles with the given perimeter."""
import math

PARAMS = {'perimeter': 60}
ANSWER = 30
VARIANTS = [{'perimeter': 24}, {'perimeter': 7}, {'perimeter': 100}]


def solve(perimeter):
    return perimeter / 2


def check(perimeter):
    out = []
    for a, b, c in ((3, 4, 5), (7, 8, 9), (2, 5, 6), (10, 4, 9)):
        k = perimeter / (a + b + c)
        a, b, c = a * k, b * k, c * k
        A = math.acos((b * b + c * c - a * a) / (2 * b * c))
        B = math.acos((a * a + c * c - b * b) / (2 * a * c))
        C = math.pi - A - B
        out.append(a * math.sin((A + C) / 2) ** 2 + b * math.sin((B + C) / 2) ** 2)
    assert max(out) - min(out) < 1e-9
    return out[0]
