"""ข้อ 15.2 — A = [[−1, 1], [0, −1]] = −(I − N) with N² = 0: Aⁿ = (−1)ⁿ(I − nN) = [[(−1)ⁿ, (−1)ⁿ⁺¹n], [0, (−1)ⁿ]] for every n ∈ Z, so
⟨A⟩ = {[[1, k], [0, 1]] : k even} ∪ {[[−1, k], [0, −1]] : k odd}.

The answer is Aⁿ for n = −3, −2, 2, 5 (as row tuples). ``check`` uses numpy matrix powers (of A⁻¹ for negative n).
"""

import numpy as np

PARAMS = {"c": 1.0}
NS = (-3, -2, 2, 5)
VARIANTS = [{"c": 2.0}, {"c": -1.0}, {"c": 0.5}]
NOTE = "The paper asks for a description of ⟨A⟩; recorded as Aⁿ at four exponents, which the closed form gives."


def solve(c=1.0):
    """A = [[−1, c], [0, −1]]: Aⁿ = [[(−1)ⁿ, (−1)ⁿ⁺¹nc], [0, (−1)ⁿ]]."""
    return tuple((((-1.0) ** n, (-1.0) ** (n + 1) * n * c + 0.0), (0.0, (-1.0) ** n)) for n in NS)


def check(c=1.0):
    A = np.array([[-1.0, c], [0.0, -1.0]])
    out = []
    for n in NS:
        M = np.linalg.matrix_power(A if n >= 0 else np.linalg.inv(A), abs(n))
        out.append(tuple(tuple(float(v) + 0.0 for v in row) for row in M))
    return tuple(out)


ANSWER = solve()
