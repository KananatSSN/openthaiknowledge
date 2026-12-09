"""ข้อ III.2 — FC ∥ BD gives [BCD] = [BFD] and EN ∥ AD gives [ADE] = [ADN], so [ABCDE] = [AFN] with AF = 9 + 4 = 13, AN = 13, FN = 10:
Heron, √(18·5·5·8) = 60 (∠ABC = 120° is not needed).

The answer is the area. ``check`` builds A, F, N, puts B on AF and D on FN, slides C along the parallel to BD through F and E along the
parallel to AD through N (random amounts), and takes the shoelace area of ABCDE.
"""

import math
import random

PARAMS = {"AB": 9.0, "BF": 4.0, "FN": 10.0, "AN": 13.0}
ANSWER = 60.0
VARIANTS = [{"BF": 3.0}, {"FN": 12.0, "AN": 12.0}, {"AB": 5.0, "BF": 6.0, "FN": 8.0, "AN": 9.0}]
TOL = 1e-6


def solve(AB=9.0, BF=4.0, FN=10.0, AN=13.0):
    a, b, c = AB + BF, FN, AN
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def check(AB=9.0, BF=4.0, FN=10.0, AN=13.0):
    AF = AB + BF
    A, F, B = (0.0, 0.0), (AF, 0.0), (AB, 0.0)
    x = (AF ** 2 + AN ** 2 - FN ** 2) / (2 * AF)
    N = (x, math.sqrt(AN ** 2 - x * x))
    rng = random.Random(11)
    t = rng.uniform(0.3, 0.7)
    D = (F[0] + t * (N[0] - F[0]), F[1] + t * (N[1] - F[1]))
    s, u = rng.uniform(0.2, 0.8), rng.uniform(-0.8, -0.2)
    C = (F[0] + s * (D[0] - B[0]), F[1] + s * (D[1] - B[1]))
    E = (N[0] + u * (D[0] - A[0]), N[1] + u * (D[1] - A[1]))
    P = [A, B, C, D, E]
    return abs(sum(P[i][0] * P[(i + 1) % 5][1] - P[(i + 1) % 5][0] * P[i][1] for i in range(5))) / 2
