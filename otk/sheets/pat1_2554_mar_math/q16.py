"""ข้อ 16 — a₁₀₁ = 100² − 99² + … + 2² − 1² + a₁ = 5050 + a₁, so a₁ = 50.

``n`` and ``value`` are the 101 and 5100. ``check`` runs the rule backwards."""
PARAMS = {'n': 101, 'value': 5100}
ANSWER = 50
VARIANTS = [{'n': 2, 'value': 5}, {'n': 100}, {'n': 11, 'value': 0}]


def solve(n, value):
    t = n - 1
    rest = value - t * (t + 1) // 2
    return rest if t % 2 == 0 else -rest


def check(n, value):
    for k in range(n - 1, 0, -1):
        value = k * k - value
    return value
