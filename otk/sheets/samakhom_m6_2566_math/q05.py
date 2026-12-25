"""ข้อ 5 — xˣ = 2 has an irrational root, so a = b can happen; a⁻ᵃ is at most e^(1/e) ≈ 1.44, so a = −b cannot; aᵃ and bᵃ need not be whole.

This is for a > 0. ``v`` = 2 stands for the whole number aᵇ. The answer is how many of the four always hold. ``check`` looks for examples."""
import math

PARAMS = {'v': 2}
ANSWER = 1
VARIANTS = [{'v': 1.5}, {'v': 0.8}, {'v': 0.5}]


def solve(v):
    # xˣ takes the values from e^(−1/e) on
    return int(v < math.exp(-1 / math.e)) + int(1 / v < math.exp(-1 / math.e))


def check(v):
    X = [k / 1000 for k in range(1, 20001)]
    same = any((a ** a - v) * (b ** b - v) <= 0 for a, b in zip(X, X[1:]))
    minus = any((a ** -a - v) * (b ** -b - v) <= 0 for a, b in zip(X, X[1:]))
    a = math.sqrt(3)
    b = math.log(v) / math.log(a)
    assert abs(a ** b - v) < 1e-9
    whole = lambda x: isinstance(x, float) and abs(x - round(x)) < 1e-6
    return (not same) + (not minus) + whole(a ** a) + (b > 0 and whole(b ** a))
