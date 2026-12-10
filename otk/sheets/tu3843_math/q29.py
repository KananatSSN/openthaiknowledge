"""ข้อ 29 — a = √(5 + 3√2) ≈ 3.040, b = √5 + √2 ≈ 3.650 and c = 3 (c² = 3c), so 1/c > 1/a > 1/b (option 3; the file highlights 4).

The answer is the option. ``solve`` compares squares exactly; ``check`` iterates the nested root."""

PARAMS = {'p': 5, 'q': 3, 'm': 2, 'k': 3}
ANSWER = 3
VARIANTS = [{'k': 4}, {'q': 1}, {'k': 2}]
NOTE = 'The file highlights choice 4; the computed order is choice 3.'


def solve(p=5, q=3, m=2, k=3):
    import math
    a2 = p + q * math.sqrt(m)
    b2 = p + m + 2 * math.sqrt(p * m)
    c2 = k * k
    inv = {"a": 1 / a2, "b": 1 / b2, "c": 1 / c2}
    order = "".join(sorted(inv, key=lambda s: -inv[s]))
    return {"abc": 1, "acb": 2, "cab": 3, "cba": 4}.get(order, 0)


def check(p=5, q=3, m=2, k=3):
    import math
    a = math.sqrt(p + q * math.sqrt(m))
    b = math.sqrt(p) + math.sqrt(m)
    c = 1.0
    for _ in range(200):
        c = math.sqrt(k * c)
    inv = {"a": 1 / a, "b": 1 / b, "c": 1 / c}
    order = "".join(sorted(inv, key=lambda s: -inv[s]))
    return {"abc": 1, "acb": 2, "cab": 3, "cba": 4}.get(order, 0)
