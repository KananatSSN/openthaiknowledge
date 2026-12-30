"""ข้อ 5 — 4x² + 19 = 2023 gives x² = 501: two numbers.

``check`` counts sign changes and zeros; e is the exponent 2023."""
PARAMS = {'e': 2023}
ANSWER = 2
VARIANTS = [{'e': 19}]


def solve(e=2023):
    return 2 if e > 19 else 1 if e == 19 else 0


def check(e=2023):
    v = [sum((k / 8) ** 2 + c for c in (2, 5, 6, 6)) - e for k in range(-400, 401)]
    return sum(a == 0 for a in v) + sum(a * b < 0 for a, b in zip(v, v[1:]))
