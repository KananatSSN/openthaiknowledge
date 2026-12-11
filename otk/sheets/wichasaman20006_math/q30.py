"""ข้อ 30 — the matrix is triangular, f(x) = x(x − 3)(x + 3) = x³ − 9x; f′ = 0 at ±√3 gives M = 6√3 ≈ 10.39 and
m = −6√3. f(±2) = ∓10, f(±1) = ∓8, f(0) = f(±3) = 0 fit, f(±4) = ±28 does not: S = {−3, …, 3}, 7 elements.

Diagonal x, x − k, x + k. ``check`` finds the extremes by scanning f on a fine grid and evaluates each f(a) as a 3 × 3
determinant by cofactors."""
import math

PARAMS = {'k': 3}
ANSWER = 7
VARIANTS = [{'k': 2}, {'k': 4}, {'k': 5}]


def solve(k=3):
    M = 2 * k ** 3 / (3 * math.sqrt(3))
    R = 2 * k + 2
    return sum(1 for a in range(-R, R + 1) if abs(a ** 3 - k * k * a) <= M)


def det3(X):
    return (X[0][0] * (X[1][1] * X[2][2] - X[1][2] * X[2][1])
            - X[0][1] * (X[1][0] * X[2][2] - X[1][2] * X[2][0])
            + X[0][2] * (X[1][0] * X[2][1] - X[1][1] * X[2][0]))


def check(k=3):
    f = lambda x: det3([[x, x, x], [0, x - k, x], [0, 0, x + k]])
    xs = [-2 * k + j * k / 50000 for j in range(200001)]
    ys = [f(x) for x in xs]
    peaks = [ys[i] for i in range(1, len(ys) - 1) if ys[i - 1] < ys[i] >= ys[i + 1]]
    pits = [ys[i] for i in range(1, len(ys) - 1) if ys[i - 1] > ys[i] <= ys[i + 1]]
    M, m = max(peaks), min(pits)
    count, a = 0, 0
    for a in range(-10 * k, 10 * k + 1):
        if m - 1e-9 <= f(a) <= M + 1e-9:
            count += 1
    return count
