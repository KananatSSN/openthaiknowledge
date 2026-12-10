"""ข้อ 33 — l + w = 20 and l² + w² = 256: 2lw = 400 − 256, so the area is 72.

The answer is the area. ``check`` finds l and w and multiplies."""

PARAMS = {'perim': 40, 'diag': 16}
ANSWER = 72.0
VARIANTS = [{'diag': 15}, {'perim': 34, 'diag': 13}, {'diag': 18}]
TOL = 1e-9


def solve(perim=40, diag=16):
    s = perim / 2
    return (s * s - diag * diag) / 2


def check(perim=40, diag=16):
    import math
    s = perim / 2
    d = math.sqrt(2 * diag * diag - s * s)
    length, w = (s + d) / 2, (s - d) / 2
    return length * w
