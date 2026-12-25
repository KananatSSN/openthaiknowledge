"""ข้อ 34 — aₙ = a₁·2/(n(n + 1)), so n²aₙ → 2a₁ = 200.

100 is ``a1``. ``check`` steps the sequence and compares two large n."""
PARAMS = {'a1': 100}
ANSWER = 200
TOL = 1e-3
VARIANTS = [{'a1': 1}, {'a1': -7}, {'a1': 12}]


def solve(a1):
    return 2 * a1


def check(a1):
    total, at = a1, {}
    for n in range(2, 8001):
        a = total / (n * n - 1)                           # S + a = n²a
        total += a
        at[n] = n * n * a
    return 2 * at[8000] - at[4000]
