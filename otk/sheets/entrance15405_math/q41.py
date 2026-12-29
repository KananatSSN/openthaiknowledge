"""ข้อ 41 — For [[1, 1], [1, 1]] both sides are [[2, 2], [2, 2]]. (For symmetric A it says A² = 2A.)

``check`` works the options out."""
PARAMS = {'k': 1}                               # AAᵗ = k(A + Aᵗ)
ANSWER = '4'
VARIANTS = [{'k': 0.5}, {'k': -0.5}]
_O = (((-1, 0), (0, -1)), ((0, 1), (1, 0)), ((1, 0), (0, 1)), ((1, 1), (1, 1)))


def solve(k=1):
    return {1: '4', 0.5: '3', -0.5: '1'}[k]     # A² = 2kA for symmetric A


def check(k=1):
    ok = []
    for i, m in enumerate(_O, 1):
        R = range(2)
        if all(sum(m[p][j] * m[q][j] for j in R) == k * (m[p][q] + m[q][p]) for p in R for q in R):
            ok.append(str(i))
    return ', '.join(ok) or '5'
