"""ข้อ 15 — a² = 3b, so 3ab = a³ = 216: a = 6, b = 12, and 3, 6, 9 has the third term b − 3.

``check`` tests the options."""
PARAMS = {'product': 216}
ANSWER = 3
VARIANTS = [{'product': 27}]                    # 3, 3, 3: b − 0, none of the options


def solve(product=216):
    a = round(product ** (1 / 3))
    k = a * a // 3 - (2 * a - 3)
    return k if 1 <= k <= 5 else 0


def check(product=216):
    a, b = next((a, b) for a in range(1, 100) for b in range(1, 400) if a * a == 3 * b and 3 * a * b == product)
    return sum(k for k in range(1, 6) if a - 3 == (b - k) - a)
