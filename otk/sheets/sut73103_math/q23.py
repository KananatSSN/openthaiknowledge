"""ข้อ 23 — รากของสมการแคแรกเทอริสติก λ² + p λ + q = 0 ของ y″ + 4y = 3 sin x (p = 0, q = 4).

λ = (−p ± √(p² − 4q))/2 = ±2i. The answer is (real part, |imaginary part|) = (0, 2).
``check`` takes the eigenvalues of the companion matrix (numpy).
"""

import cmath

import numpy as np

PARAMS = {"p": 0.0, "q": 4.0}
ANSWER = (0.0, 2.0)
VARIANTS = [{"q": 9.0}, {"p": 2.0, "q": 5.0}, {"p": -4.0, "q": 13.0}]


def solve(p=0.0, q=4.0):
    root = (-p + cmath.sqrt(p * p - 4 * q)) / 2
    return (root.real, abs(root.imag))


def check(p=0.0, q=4.0):
    eig = np.linalg.eigvals(np.array([[0.0, 1.0], [-q, -p]]))
    top = max(eig, key=lambda z: z.imag)
    return (float(top.real), float(abs(top.imag)))
